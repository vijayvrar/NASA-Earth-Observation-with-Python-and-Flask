
import earthaccess

# Import our common NASA Earthdata authentication
from earthdata_auth import auth

# ---------------------------------
# 1. Define location: Madurai
# ---------------------------------

latitude = 9.9252
longitude = 78.1198

# ---------------------------------
# 2. Search Landsat HLS data
# ---------------------------------

granules = earthaccess.search_data(
    short_name="HLSL30",
    point=(longitude, latitude),
    temporal=("2026-01-01", "2026-11-12"),
    count=10
)

# ---------------------------------
# 3. Display search results
# ---------------------------------

print("\nLANDSAT HLS SCENES FOUND:", len(granules))

for granule in granules:

    metadata = granule["umm"]

    temporal = metadata.get("TemporalExtent", {})
    date_info = temporal.get("RangeDateTime", {})

    print("\n-----------------------------")

    print("Scene ID:", metadata.get("GranuleUR"))

    print(
        "Acquisition Date:",
        date_info.get("BeginningDateTime")
    )