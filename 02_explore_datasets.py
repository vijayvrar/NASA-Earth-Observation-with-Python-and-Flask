
import earthaccess
from earthdata_auth import auth

# Search for HLS datasets
collections = earthaccess.search_datasets(
    keyword="Harmonized Landsat Sentinel",
    count=20
)

print("DATASETS FOUND:", len(collections))

# Display collection metadata
for collection in collections:

    # Collection details are inside the UMM metadata
    metadata = collection.get("umm", {})

    print("\n-----------------------------")

    print("Title:", metadata.get("EntryTitle"))
    print("Short Name:", metadata.get("ShortName"))
    print("Version:", metadata.get("Version"))