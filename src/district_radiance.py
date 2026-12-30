"""Annual VIIRS night-time radiance per Sri Lankan district.

Usage: python src/district_radiance.py --project YOUR_CLOUD_PROJECT_ID
"""

import argparse
import csv
from pathlib import Path

import ee

# Each year comes from the collection that covers it.
COLLECTIONS = {
    "NOAA/VIIRS/DNB/ANNUAL_V21": range(2013, 2022),
    "NOAA/VIIRS/DNB/ANNUAL_V22": range(2022, 2025),
}
BANDS = ["average", "average_masked", "median_masked", "cf_cvg"]
OUTPUT = Path("data/processed/district_radiance.csv")


def districts():
    boundaries = ee.FeatureCollection("WM/geoLab/geoBoundaries/600/ADM2")
    result = boundaries.filter(ee.Filter.eq("shapeGroup", "LKA"))
    count = result.size().getInfo()
    if count != 25:
        raise SystemExit(f"Expected 25 districts, found {count}. Check the boundaries.")
    return result


def year_rows(collection_id, year, regions):
    images = ee.ImageCollection(collection_id).filterDate(f"{year}-01-01", f"{year + 1}-01-01")
    found = images.size().getInfo()
    if found != 1:
        print(f"Skipping {year}: {found} images in {collection_id}")
        return []
    image = images.first()
    reducer = ee.Reducer.mean().combine(ee.Reducer.median(), sharedInputs=True)
    stats = image.select(BANDS).reduceRegions(
        collection=regions,
        reducer=reducer,
        scale=image.select("average").projection().nominalScale(),
    )
    rows = []
    for feature in stats.getInfo()["features"]:
        properties = feature["properties"]
        row = {"district": properties["shapeName"], "year": year, "source": collection_id}
        for band in BANDS:
            for stat in ("mean", "median"):
                row[f"{band}_{stat}"] = properties.get(f"{band}_{stat}")
        rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, help="Google Cloud project ID")
    args = parser.parse_args()

    ee.Initialize(project=args.project)
    regions = districts()

    rows = []
    for collection_id, years in COLLECTIONS.items():
        for year in years:
            rows.extend(year_rows(collection_id, year, regions))
    if not rows:
        raise SystemExit("No data returned.")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {OUTPUT}")


if __name__ == "__main__":
    main()
