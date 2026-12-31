
import earthaccess
import rasterio
import numpy as np

from pathlib import Path
from rasterio.windows import Window
from rasterio.warp import transform
from PIL import Image
from datetime import date, timedelta

from earthdata_auth import auth


def generate_images(lat, lon):

    # 1. Project folders
    BASE_DIR = Path(__file__).resolve().parent

    output = BASE_DIR / "output"
    static = BASE_DIR / "static"

    output.mkdir(exist_ok=True)
    static.mkdir(exist_ok=True)

    # 2. Search NASA Earthdata
    print("Searching NASA Earthdata...")

    end_date = date.today()
    start_date = end_date - timedelta(days=3 * 365)

    granules = earthaccess.search_data(
        short_name="HLSL30",
        point=(lon, lat),
        temporal=(
            start_date.isoformat(),
            end_date.isoformat()
        ),
        cloud_cover=(0, 10),
        count=20
    )

    if not granules:
        raise ValueError("No satellite images found.")

    # 3. Select latest scene
    granule = max(
        granules,
        key=lambda g: g["umm"]["TemporalExtent"]
        ["RangeDateTime"]["BeginningDateTime"]
    )

    metadata = granule["umm"]
    scene = metadata["GranuleUR"]

    print("Selected scene:", scene)

    # 4. Find RGB band URLs
    urls = {}

    for item in metadata["RelatedUrls"]:

        url = item.get("URL", "")

        for band in ["B04", "B03", "B02"]:

            if (
                item.get("Type") == "GET DATA"
                and url.endswith(f".{band}.tif")
            ):
                urls[band] = url

    if len(urls) != 3:
        raise ValueError("RGB bands not found.")

    # 5. Download RGB bands
    for band, url in urls.items():

        print("Downloading", band)

        earthaccess.download(
            [url],
            local_path=str(output)
        )

    # 6. Locate downloaded files
    paths = {
        band: next(
            output.glob(f"*{scene}*.{band}.tif")
        )
        for band in ["B04", "B03", "B02"]
    }

    # 7. Calculate crop window
    with rasterio.open(paths["B04"]) as src:

        x, y = transform(
            "EPSG:4326",
            src.crs,
            [lon],
            [lat]
        )

        row, col = src.index(x[0], y[0])

        if not (0 <= row < src.height and 0 <= col < src.width):
            raise ValueError(
                "Coordinates outside selected image tile."
            )

        window = Window(
            col - 250,
            row - 250,
            500,
            500
        )

    # 8. Read RGB bands
    with rasterio.open(paths["B04"]) as src:
        red = src.read(
            1,
            window=window,
            boundless=True,
            fill_value=0
        )

    with rasterio.open(paths["B03"]) as src:
        green = src.read(
            1,
            window=window,
            boundless=True,
            fill_value=0
        )

    with rasterio.open(paths["B02"]) as src:
        blue = src.read(
            1,
            window=window,
            boundless=True,
            fill_value=0
        )

    # 9. Calculate common brightness range
    all_bands = np.concatenate([
        red.ravel(),
        green.ravel(),
        blue.ravel()
    ])

    # Exclude zero-filled pixels from boundary areas
    valid_pixels = all_bands[all_bands != 0]

    if valid_pixels.size == 0:
        raise ValueError("No valid image pixels found.")

    lower, upper = np.percentile(
        valid_pixels,
        [2, 98]
    )

    # 10. Enhance RGB bands
    def enhance(band):

        band = band.astype(np.float32)

        if upper <= lower:
            return np.zeros(
                band.shape,
                dtype=np.uint8
            )

        band = np.clip(band, lower, upper)

        return (
            (band - lower) / (upper - lower) * 255
        ).astype(np.uint8)

    # 11. Combine RGB bands
    crop_rgb = np.dstack([
        enhance(red),
        enhance(green),
        enhance(blue)
    ])

    # 12. Save satellite image
    image_path = static / "landsat_rgb_500.png"

    Image.fromarray(crop_rgb).save(image_path)

    print("\nRGB satellite image generated successfully!")
    print("Scene:", scene)
    print("Image dimensions:", crop_rgb.shape[1], "x", crop_rgb.shape[0])
    print("Saved:", image_path)

    return scene