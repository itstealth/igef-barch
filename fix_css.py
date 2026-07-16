import os
import re

filepath = 'css/custom.css'
if os.path.exists(filepath):
    with open(filepath, 'r') as f:
        css = f.read()
    
    # We use regex to safely replace the entire .hero-bg block, regardless of exact contents
    # It might be .hero-bg{background-image:linear-gradient(...),url(...);...}
    
    new_bg = ".hero-bg{background-color:#1a1a1a;background-size:cover;background-position:center;}@media(max-width:767px){.hero-bg{background-image:linear-gradient(rgba(0,0,0,0.45),rgba(0,0,0,0.6)),url('../images_webp/Architecture_mobile.webp');}}@media(min-width:768px){.hero-bg{background-image:linear-gradient(rgba(0,0,0,0.45),rgba(0,0,0,0.6)),url('../images_webp/Architecture.webp');}}"
    
    css = re.sub(r'\.hero-bg\s*\{[^\}]+\}', new_bg, css)
    
    with open(filepath, 'w') as f:
        f.write(css)
    
    print(f"Updated {filepath}")
