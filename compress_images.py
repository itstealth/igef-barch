from PIL import Image
import os

images = [
    "images/Architecture.png",
    "images/newbanners.jpeg",
    "images/bannersimg.png",
    "images/about-igef.png"
]

os.makedirs("images_webp", exist_ok=True)

for img_path in images:
    if os.path.exists(img_path):
        filename = os.path.basename(img_path)
        name, _ = os.path.splitext(filename)
        webp_path = os.path.join("images_webp", name + ".webp")
        
        print(f"Converting {img_path} to {webp_path}...")
        try:
            img = Image.open(img_path)
            # Convert RGBA to RGB for JPEG-like compression if needed
            if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):
                # Keep transparency for WebP, it supports alpha!
                pass
            img.save(webp_path, "WEBP", quality=75, method=6)
            print(f"Success! {os.path.getsize(img_path)} -> {os.path.getsize(webp_path)} bytes")
        except Exception as e:
            print(f"Failed to convert {img_path}: {e}")
