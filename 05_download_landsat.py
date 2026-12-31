
import earthaccess
from pathlib import Path

from earthdata_auth import auth

# 1. Define Madurai coordinates
latitude = 9.9252
longitude = 78.1198

# 2. Search for one Landsat HLS granule
granules = earthaccess.search_data(
    short_name="HLSL30",
    point=(longitude, latitude),
    temporal=("2026-01-01", "2026-11-12"),
    count=1
)

if not granules:
    print("No Landsat scenes found.")

else:
    # 3. Select the first granule
    granule = granules[0]

    print("Selected scene:", granule["umm"]["GranuleUR"])

    # 4. Get the data URLs
    links = granule["umm"].get("RelatedUrls", [])

    # 5. Select only RGB bands
    selected_urls = []

    for link in links:
        description = link.get("Description", "")

        if link.get("Type") == "GET DATA":
            if any(
                description.endswith(f".{band}.tif")
                for band in ["B02", "B03", "B04"]
            ):
                selected_urls.append(link["URL"])

    # 6. Download selected bands
    output_folder = Path("output")
    output_folder.mkdir(exist_ok=True)

    files = earthaccess.download(
        selected_urls,
        local_path=str(output_folder)
    )

    print("\nDOWNLOAD COMPLETED")

    for file in files:
        print(file)