from PIL import Image
import os

os.makedirs("images_webp", exist_ok=True)

# 1. Architecture mobile hero
img_path = "images/Architecture.png"
if os.path.exists(img_path):
    webp_path = "images_webp/Architecture_mobile.webp"
    try:
        img = Image.open(img_path)
        # Resize based on 767px width
        ratio = 767 / float(img.size[0])
        hsize = int((float(img.size[1]) * float(ratio)))
        img = img.resize((767, hsize), Image.Resampling.LANCZOS)
        img.save(webp_path, "WEBP", quality=75, method=6)
        print(f"Created {webp_path}: {os.path.getsize(webp_path)} bytes")
    except Exception as e:
        print(f"Failed to convert {img_path}: {e}")

# 2. logo_bold_mobile
img_path = "images/logo_bold.webp"
if os.path.exists(img_path):
    webp_path = "images_webp/logo_bold_mobile.webp"
    try:
        img = Image.open(img_path)
        # Resize based on 767px width
        ratio = 767 / float(img.size[0])
        hsize = int((float(img.size[1]) * float(ratio)))
        img = img.resize((767, hsize), Image.Resampling.LANCZOS)
        img.save(webp_path, "WEBP", quality=75, method=6)
        print(f"Created {webp_path}: {os.path.getsize(webp_path)} bytes")
    except Exception as e:
        print(f"Failed to convert {img_path}: {e}")

# 3. 24-Years-Logo_mobile
img_path = "images/24-Years-Logo.png"
if os.path.exists(img_path):
    webp_path = "images_webp/24-Years-Logo_mobile.webp"
    try:
        img = Image.open(img_path)
        # The logo is already 120x113, so just convert to webp
        img.save(webp_path, "WEBP", quality=80, method=6)
        print(f"Created {webp_path}: {os.path.getsize(webp_path)} bytes")
    except Exception as e:
        print(f"Failed to convert {img_path}: {e}")
