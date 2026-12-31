
import rasterio
import numpy as np

from PIL import Image
from pathlib import Path

# 1. Output folder
output = Path("output")

# 2. Find all Red band files
red_files = list(output.glob("*.B04.tif"))

if not red_files:
    raise FileNotFoundError("No Red band files found.")

# 3. Enhance band values
def enhance(band):

    band = band.astype(np.float32)

    lower, upper = np.percentile(band, [2, 98])

    if upper <= lower:
        return np.zeros(band.shape, dtype=np.uint8)

    band = np.clip(band, lower, upper)

    return (
        (band - lower) / (upper - lower) * 255
    ).astype(np.uint8)


# 4. Process every available scene
for red_path in red_files:

    scene_id = red_path.name.replace(".B04.tif", "")

    green_path = output / f"{scene_id}.B03.tif"
    blue_path = output / f"{scene_id}.B02.tif"

    # Check matching bands
    if not green_path.exists() or not blue_path.exists():
        print("Skipping incomplete scene:", scene_id)
        continue

    print("\nProcessing:", scene_id)

    # Read RGB bands
    with rasterio.open(red_path) as src:
        red = src.read(1)

    with rasterio.open(green_path) as src:
        green = src.read(1)

    with rasterio.open(blue_path) as src:
        blue = src.read(1)

    print("Image dimensions:", red.shape)

    # Enhance bands
    red = enhance(red)
    green = enhance(green)
    blue = enhance(blue)

    # Combine RGB
    rgb = np.dstack((red, green, blue))

    # Save complete image
    image = Image.fromarray(rgb)

    image_path = output / f"{scene_id}_RGB.png"

    image.save(image_path)

    print("Saved:", image_path)


print("\nAll RGB satellite images generated successfully!")