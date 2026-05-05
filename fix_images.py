import os
import re
import urllib.request

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

images = {
    "hero": "https://images.pexels.com/photos/17390977/pexels-photo-17390977.jpeg?auto=compress&cs=tinysrgb&w=1600",
    "beach": "https://images.pexels.com/photos/1150493/pexels-photo-1150493.jpeg?auto=compress&cs=tinysrgb&w=1600",
    "jungle": "https://images.pexels.com/photos/2387873/pexels-photo-2387873.jpeg?auto=compress&cs=tinysrgb&w=1600",
    "pool": "https://images.pexels.com/photos/1268855/pexels-photo-1268855.jpeg?auto=compress&cs=tinysrgb&w=1600",
    "modern": "https://images.pexels.com/photos/258154/pexels-photo-258154.jpeg?auto=compress&cs=tinysrgb&w=1600",
    "romantic": "https://images.pexels.com/photos/1024960/pexels-photo-1024960.jpeg?auto=compress&cs=tinysrgb&w=1600",
    "living": "https://images.pexels.com/photos/1571460/pexels-photo-1571460.jpeg?auto=compress&cs=tinysrgb&w=1600",
    "bed": "https://images.pexels.com/photos/164595/pexels-photo-164595.jpeg?auto=compress&cs=tinysrgb&w=1600",
    "bath": "https://images.pexels.com/photos/1910472/pexels-photo-1910472.jpeg?auto=compress&cs=tinysrgb&w=1600",
    "culture": "https://images.pexels.com/photos/2101530/pexels-photo-2101530.jpeg?auto=compress&cs=tinysrgb&w=1600",
    "testim": "https://images.pexels.com/photos/1430677/pexels-photo-1430677.jpeg?auto=compress&cs=tinysrgb&w=1600"
}

# Add user agent to avoid basic blocks
opener = urllib.request.build_opener()
opener.addheaders = [('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)')]
urllib.request.install_opener(opener)

os.makedirs('images/pexels', exist_ok=True)

for key, url in images.items():
    path = os.path.join('images/pexels', f'{key}.jpg')
    if not os.path.exists(path):
        try:
            urllib.request.urlretrieve(url, path)
            print(f"Downloaded {key}")
        except Exception as e:
            print(f"Error downloading {key}: {e}")

# Replace Pexels hotlinks with local paths
for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    for key, url in images.items():
        # Using exact string replacement for safety
        content = content.replace(url, f"images/pexels/{key}.jpg")
        # In case the ampersand was encoded
        content = content.replace(url.replace('&', '&amp;'), f"images/pexels/{key}.jpg")
        
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Updated HTML to use local references seamlessly.")
