import re
import os
from PIL import Image

def get_image_dimensions(filepath):
    try:
        with Image.open(filepath) as img:
            return img.size
    except Exception as e:
        return None, None

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

def process_img(match):
    img_tag = match.group(0)
    
    # If width or height already exists, skip
    if 'width=' in img_tag and 'height=' in img_tag:
        return img_tag
        
    src_match = re.search(r'src="([^"]+)"', img_tag)
    if not src_match:
        return img_tag
        
    src = src_match.group(1)
    
    # Check if the file exists locally
    # It could be 'images_webp/...', 'images/...'
    filepath = src
    if src.startswith('/'):
        filepath = '.' + src
        
    if not os.path.exists(filepath):
        return img_tag
        
    width, height = get_image_dimensions(filepath)
    if width and height:
        if 'width=' not in img_tag:
            img_tag = img_tag.replace('<img ', f'<img width="{width}" height="{height}" ')
        elif 'height=' not in img_tag:
            # this is rare, usually both or none
            pass
            
    return img_tag

new_html = re.sub(r'<img [^>]*>', process_img, html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_html)
