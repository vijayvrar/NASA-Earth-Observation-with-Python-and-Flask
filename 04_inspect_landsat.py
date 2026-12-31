
import earthaccess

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

print("GRANULES FOUND:", len(granules))

# 3. Inspect the first granule
if granules:

    granule = granules[0]
    metadata = granule["umm"]

    print("\nSCENE INFORMATION")
    print("-----------------------------")

    print("Scene ID:", metadata.get("GranuleUR"))

    # 4. Display available data links
    print("\nAVAILABLE DATA LINKS")
    print("-----------------------------")

    for link in metadata.get("RelatedUrls", []):

        print("\nType:", link.get("Type"))
        print("Description:", link.get("Description"))
        print("URL:", link.get("URL"))

else:
    print("No Landsat scenes found.")