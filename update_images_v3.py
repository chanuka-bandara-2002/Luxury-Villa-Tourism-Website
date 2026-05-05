import os

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

# We'll map previous image references to the user's authentic images
replacements = {
    "images/sl_hero.png": "images/user_sl_1.png",
    "images/beach.png": "images/user_sl_2.jpg",
    "images/hero.png": "images/user_sl_3.jpg",
    "images/interior.png": "images/user_sl_4.png",
    "images/jungle.png": "images/user_sl_5.jpg",
    "images/pool.png": "images/user_sl_2.jpg"
}

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    for old_text, new_text in replacements.items():
        content = content.replace(old_text, new_text)
        
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Updated HTML files to point to user supplied authentic Sri Lankan images.")
