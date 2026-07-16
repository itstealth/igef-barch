import os

filepath = 'index.html'
if os.path.exists(filepath):
    with open(filepath, 'r') as f:
        html = f.read()
    
    html = html.replace('images/about-igef.png', 'images_webp/about-igef.webp')
    html = html.replace('images/newbanners.jpeg', 'images_webp/newbanners.webp')
    html = html.replace('images/bannersimg.png', 'images_webp/bannersimg.webp')
    
    with open(filepath, 'w') as f:
        f.write(html)
    
    print(f"Updated image paths in {filepath}")
