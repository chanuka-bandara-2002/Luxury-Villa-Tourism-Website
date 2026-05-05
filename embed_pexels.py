import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

# The contextual Pexels URLs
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

def replace_images(content, filename):
    # This function uses regex to replace our currently applied "images/user_sl_*.ext" or "images/*.png" strings
    
    # Hero/Banner
    content = re.sub(r'src="images/(user_sl_1|sl_hero|hero)\.[a-z]+"(.*?)alt="Luxury Villa Infinity Pool"', f'src="{images["hero"]}"\\2alt="Luxury Villa Infinity Pool"', content)
    
    # Categories
    content = re.sub(r'src="images/[^"]+"(.*?)alt="Beachfront"', f'src="{images["beach"]}"\\1alt="Beachfront"', content)
    content = re.sub(r'src="images/[^"]+"(.*?)alt="Private Pool"', f'src="{images["pool"]}"\\1alt="Private Pool"', content)
    content = re.sub(r'src="images/[^"]+"(.*?)alt="Jungle Retreat"', f'src="{images["jungle"]}"\\1alt="Jungle Retreat"', content)
    content = re.sub(r'src="images/[^"]+"(.*?)alt="Modern Luxury"', f'src="{images["modern"]}"\\1alt="Modern Luxury"', content)
    
    # Testimonials (Avatars can remain user.me, but let's change CTA BG)
    content = re.sub(r'src="images/[^"]+"(.*?)alt="CTA BG"', f'src="{images["romantic"]}"\\1alt="CTA BG"', content)

    # Details
    content = re.sub(r'src="images/[^"]+"(.*?)alt="Main View"', f'src="{images["hero"]}"\\1alt="Main View"', content)
    content = re.sub(r'src="images/[^"]+"(.*?)alt="Bedroom"', f'src="{images["bed"]}"\\1alt="Bedroom"', content)
    content = re.sub(r'src="images/[^"]+"(.*?)alt="Pool"', f'src="{images["pool"]}"\\1alt="Pool"', content)
    content = re.sub(r'src="images/[^"]+"(.*?)alt="Bathroom"', f'src="{images["bath"]}"\\1alt="Bathroom"', content)
    content = re.sub(r'src="images/[^"]+"(.*?)alt="View"', f'src="{images["beach"]}"\\1alt="View"', content)
    
    # About
    content = re.sub(r'src="images/[^"]+"(.*?)alt="Aura Hospitality"', f'src="{images["culture"]}"\\1alt="Aura Hospitality"', content)
    content = re.sub(r'src="images/[^"]+"(.*?)alt="Private Concierge"', f'src="{images["testim"]}"\\1alt="Private Concierge"', content)

    # Fallback to replace ANY remaining images/.* images dynamically based on index
    # We will just replace all remaining occurrences of 'images/xyz.png' with hero or modern to avoid broken links
    def fallback_repl(match):
        return f'src="{images["modern"]}"'

    content = re.sub(r'src="images/(?!avatar)[^"]+"\b(?!.*alt="(?:Aura Hospitality|Luxury Villa|Beachfront|Private Pool|Jungle Retreat|Modern Luxury|CTA BG|Main View|Bedroom|Bathroom|Pool|View|Private Concierge)")', f'src="{images["modern"]}"', content)
    
    return content

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    new_content = replace_images(content, file)
        
    with open(file, 'w', encoding='utf-8') as f:
        f.write(new_content)

print("Applied beautifully curated Pexels photos contextually across all files.")
