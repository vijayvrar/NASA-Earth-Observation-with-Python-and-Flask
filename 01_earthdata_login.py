
import earthaccess
from earthdata_auth import auth


# Connect to NASA Earthdata
auth = earthaccess.login()

# Check authentication
if auth.authenticated:
    print("NASA Earthdata login successful!")
else:
    print("NASA Earthdata login failed.")