# LankaDarkSky

A study of artificial light pollution and dark-sky availability in Sri Lanka.
See [the research plan](docs/research-plan.md).

## Setup

1. Register for Earth Engine (noncommercial): https://code.earthengine.google.com/register
2. In PowerShell:

```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
earthengine authenticate
python src/district_radiance.py --project YOUR_CLOUD_PROJECT_ID
```

The output is written to `data/processed/district_radiance.csv`.
