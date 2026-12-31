
import earthaccess
import os
from dotenv import load_dotenv

# Load credentials from .env
load_dotenv()

username = os.getenv("EARTHDATA_USERNAME")
password = os.getenv("EARTHDATA_PASSWORD")

# Connect to NASA Earthdata
auth = earthaccess.login()

# Check authentication
if auth.authenticated:
    print("NASA Earthdata login successful!")
else:
    print("NASA Earthdata login failed.")