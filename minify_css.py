import re
import os

filepath = 'css/custom.css'
if os.path.exists(filepath):
    with open(filepath, 'r') as f:
        css = f.read()
    
    # Update WebP reference
    css = css.replace("Architecture.png", "Architecture.webp")
    
    # Simple Minification
    # 1. Remove comments
    css = re.sub(r'/\*[\s\S]*?\*/', '', css)
    # 2. Remove whitespace around structural characters
    css = re.sub(r'\s*([\{\}\:\;\,\>])\s*', r'\1', css)
    # 3. Remove newlines
    css = css.replace('\n', '')
    # 4. Remove extra spaces
    css = re.sub(r'\s+', ' ', css)
    
    with open(filepath, 'w') as f:
        f.write(css.strip())
        
    print(f"Minified {filepath}")
