import os
import re

filepath = 'index.html'
if os.path.exists(filepath):
    with open(filepath, 'r') as f:
        html = f.read()
    
    # 1. Update preload for hero image
    old_preload = '<link rel="preload" href="images_webp/Architecture.webp" as="image" fetchpriority="high" />'
    new_preload = '''<!-- Preloads for LCP and Fonts -->
  <link rel="preload" href="images_webp/Architecture_mobile.webp" as="image" media="(max-width: 767px)" fetchpriority="high" />
  <link rel="preload" href="images_webp/Architecture.webp" as="image" media="(min-width: 768px)" fetchpriority="high" />'''
    html = html.replace('<!-- Preloads for LCP and Fonts -->\n  <link rel="preload" href="images_webp/Architecture.webp" as="image" fetchpriority="high" />', new_preload)

    # 2. Add min-height to lead form
    old_form = '<div class="npf_wgts" data-height="415px" data-w="43a95eede1de9c18c5f7cc23a822c538"></div>'
    new_form = '<div class="npf_wgts" data-height="415px" data-w="43a95eede1de9c18c5f7cc23a822c538" style="min-height: 415px;"></div>'
    html = html.replace(old_form, new_form)

    # 3. Update setTimeout script block
    old_timeout = 'setTimeout(loadDeferredScripts, 3500);'
    new_timeout = '''if (window.innerWidth >= 768) {
      setTimeout(loadDeferredScripts, 3500);
    }'''
    html = html.replace(old_timeout, new_timeout)
    
    # 4. Update logos
    old_logo1 = '<img width="3174" height="867" fetchpriority="high" src="images/logo_bold.webp"'
    new_logo1 = '<img width="3174" height="867" fetchpriority="high" src="images/logo_bold.webp" srcset="images_webp/logo_bold_mobile.webp 767w, images/logo_bold.webp 3174w" sizes="(max-width: 767px) 767px, 3174px"'
    html = html.replace(old_logo1, new_logo1)

    old_logo2 = '<img width="120" height="113" fetchpriority="high" src="images/24-Years-Logo.png"'
    new_logo2 = '<img width="120" height="113" fetchpriority="high" src="images/24-Years-Logo.png" srcset="images_webp/24-Years-Logo_mobile.webp 767w, images/24-Years-Logo.png 120w" sizes="(max-width: 767px) 767px, 120px"'
    html = html.replace(old_logo2, new_logo2)
    
    with open(filepath, 'w') as f:
        f.write(html)
        
    print("Updated index.html")
