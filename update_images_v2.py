import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

# The list of local AI-generated images
local_images = [
    'images/sl_hero.png', 
    'images/beach.png', 
    'images/pool.png', 
    'images/jungle.png', 
    'images/interior.png', 
    'images/hero.png'
]

# We want specific mapping for better context
def assign_image(url, index):
    u = url.lower()
    if '1600596542815-ffad4c1539a9' in u or '1613490908575' in u: return 'images/sl_hero.png' # Hero
    if '1499793983690' in u or '1520250497591' in u: return 'images/beach.png' # Beach
    if '1572120360610' in u or '1610641818989' in u: return 'images/pool.png' # Pool
    if '1510798831971' in u or '1590073844006' in u: return 'images/jungle.png' # Jungle
    return local_images[index % len(local_images)]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find all Unsplash URLs
    urls = re.findall(r'https://images.unsplash.com/[^\s"\'<>]+', content)
    unique_urls = list(set(urls))
    
    # Replace URLs
    for i, url in enumerate(unique_urls):
        content = content.replace(url, assign_image(url, i))
        
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Replaced Unsplash URLs with local AI Sri Lankan generated images.")
