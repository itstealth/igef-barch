import re
import os

files_to_fix = ['css/custom.css', 'css/tailwind.min.css']

for filepath in files_to_fix:
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            content = f.read()
        
        # Replace url('images/...) with url('../images/...)
        content = re.sub(r"url\(['\"]?(?:\./)?images/", "url('../images/", content)
        # Replace url('images_webp/...) with url('../images_webp/...)
        content = re.sub(r"url\(['\"]?(?:\./)?images_webp/", "url('../images_webp/", content)
        
        with open(filepath, 'w') as f:
            f.write(content)

print("Paths fixed!")
