# NASA Earth Observation with Python and Flask

Course source code for accessing NASA Earthdata, exploring Harmonized Landsat and Sentinel-2 (HLS) datasets, processing Landsat satellite bands, and building a Flask-based satellite imagery viewer.

## Repository structure

- `01_earthdata_login.py` — authenticate with NASA Earthdata.
- `02_explore_datasets.py` — explore HLS dataset collections.
- `03_search_landsat.py` — search HLSL30 satellite scenes.
- `04_inspect_landsat.py` — inspect scene metadata and data links.
- `05_download_landsat.py` — download the RGB bands.
- `06_create_rgb.py` — combine Red, Green and Blue bands into RGB images.
- `earthdata_auth.py` — shared NASA Earthdata authentication helper.
- `eo.py` — satellite search, download, crop and RGB processing workflow.
- `app.py` — Flask application.
- `templates/index.html` — web interface.
- `requirements.txt` — Python dependencies.

## Requirements

- Python 3.10 or later
- A NASA Earthdata account: https://urs.earthdata.nasa.gov/

## Setup

1. Clone this repository.
2. (Recommended) Create and activate a Python virtual environment.
3. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Configure NASA Earthdata authentication for the `earthaccess` library. The scripts call `earthaccess.login()`; follow the library's authentication prompts or supported credential setup for your environment.

## Run the lesson scripts

Run the scripts from the repository root, in lesson order:

```bash
python 01_earthdata_login.py
python 02_explore_datasets.py
python 03_search_landsat.py
python 04_inspect_landsat.py
python 05_download_landsat.py
python 06_create_rgb.py
```

The download and RGB lessons create an `output/` folder containing downloaded GeoTIFF bands and generated RGB images.

## Run the Flask application

From the repository root:

```bash
python app.py
```

Open the local URL printed by Flask (normally http://127.0.0.1:5000), enter latitude and longitude, and select **Get Satellite Image**.

The application searches NASA HLSL30 data, downloads the required bands, creates a 500 × 500 pixel RGB preview, and displays it in the browser.

## RGB bands used

- B04 — Red
- B03 — Green
- B02 — Blue

## Security and data notes

- Never commit NASA Earthdata passwords, access tokens, `.env` files or `.netrc` files.
- Downloaded satellite data and generated imagery are excluded through `.gitignore`.
- The Flask development server is intended for local learning and testing, not production hosting.
- The current example saves the preview to a fixed filename, `static/landsat_rgb_500.png`; simultaneous requests may overwrite the same image.

