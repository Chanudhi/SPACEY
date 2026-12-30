# Research plan

Working title: *Spatiotemporal Dynamics of Artificial Night-Time Illumination and
Dark-Sky Availability in Sri Lanka*

Duration: January to December 2027. These are provisional defaults: advanced modelling,
ground validation, a web platform, and a paper.

## Questions

1. Where and how fast has night-time radiance changed across Sri Lanka since 2013?
2. Which regions offer the best conditions for ground-based observation?
3. How well does satellite radiance predict sky brightness measured from the ground?

## Data

| Purpose | Earth Engine ID / source |
| --- | --- |
| Radiance, 2013–2021 | `NOAA/VIIRS/DNB/ANNUAL_V21` |
| Radiance, 2022 onwards | `NOAA/VIIRS/DNB/ANNUAL_V22` |
| District boundaries | geoBoundaries ADM2 (check: 25 districts) |
| Elevation and terrain | SRTM |
| Cloud and humidity | ERA5 |
| Aerosols | MODIS |

## Method decisions

- **Version join.** V2.1 and V2.2 are processed separately. Look for a step between
  2021 and 2022 over stable areas before fitting any trend across it.
- **2012.** Excluded from annual trends because it is incomplete.
- **Dark pixels.** Report absolute change alongside percentage change. Percentages are
  unstable when the starting radiance is near zero.
- **Skyglow.** A dark pixel can still have a bright sky from a city far away. Model light
  propagating from surrounding sources (start with Walker's law, intensity ∝ distance^-2.5)
  instead of using only the radiance at the site. This is the main astrophysics
  contribution. Compare the results with Falchi et al. (2016), *World Atlas of
  Artificial Night Sky Brightness*.
- **Weights.** Test how site rankings change as the suitability weights vary.

## Limitations to state in the paper

- VIIRS DNB is nearly blind to blue light, so a change to white LEDs can look like
  dimming.
- The satellite passes after midnight, so evening lighting is not captured.
- Upward radiance is not sky brightness. No conversion to Bortle class or
  mag/arcsec² without calibrated ground measurements.
- Cloud-free observation counts fall in the monsoon seasons. Report coverage.

## Ground validation

Use a Sky Quality Meter on clear, moonless nights, with sites spread from bright to dark.
Night access to Horton Plains, Yala, Wilpattu and Knuckles may be restricted. Arrange
permission first and do not plan to work there alone.

## Milestones

| Month (2027) | Outcome |
| --- | --- |
| Jan | Literature review, Earth Engine access, district time series |
| Feb–Mar | Cleaned radiance rasters, coverage checks, national maps |
| Apr–May | Trends, hotspot analysis |
| Jun | Skyglow and suitability model |
| Jul | Ground measurements (check weather and moon phase per site) |
| Aug–Sep | Web platform |
| Oct | Paper draft |
| Nov–Dec | Feedback, revision, submission |
