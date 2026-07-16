import os

files_to_fix = ['css/custom.css', 'css/tailwind.min.css']

for filepath in files_to_fix:
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            content = f.read()
        
        # Replace occurrences safely
        # No quotes
        content = content.replace("url(images/", "url(../images/")
        content = content.replace("url(./images/", "url(../images/")
        content = content.replace("url(images_webp/", "url(../images_webp/")
        content = content.replace("url(./images_webp/", "url(../images_webp/")
        
        # Single quotes
        content = content.replace("url('images/", "url('../images/")
        content = content.replace("url('./images/", "url('../images/")
        content = content.replace("url('images_webp/", "url('../images_webp/")
        content = content.replace("url('./images_webp/", "url('../images_webp/")

        # Double quotes
        content = content.replace('url("images/', 'url("../images/')
        content = content.replace('url("./images/', 'url("../images/')
        content = content.replace('url("images_webp/', 'url("../images_webp/')
        content = content.replace('url("./images_webp/', 'url("../images_webp/')
        
        with open(filepath, 'w') as f:
            f.write(content)

print("Paths fixed safely!")
