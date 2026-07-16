from PIL import Image, ImageFile
import os

ImageFile.LOAD_TRUNCATED_IMAGES = True

img_path = "images/newbanners.jpeg"
if os.path.exists(img_path):
    webp_path = "images_webp/newbanners.webp"
    
    print(f"Converting {img_path} to {webp_path}...")
    try:
        img = Image.open(img_path)
        img.save(webp_path, "WEBP", quality=75, method=6)
        print(f"Success! {os.path.getsize(img_path)} -> {os.path.getsize(webp_path)} bytes")
    except Exception as e:
        print(f"Failed to convert {img_path}: {e}")
