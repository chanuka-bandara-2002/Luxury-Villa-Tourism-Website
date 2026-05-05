import os

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

replacements = {
    "Bali, Indonesia": "Mirissa, Sri Lanka",
    "Santorini, Greece": "Galle Fort, Sri Lanka",
    "Amalfi Coast, Italy": "Tangalle, Sri Lanka",
    "Maldives": "Ahangama, Sri Lanka",
    "Aspen, USA": "Nuwara Eliya, Sri Lanka",
    "Phuket, Thailand": "Sigiriya, Sri Lanka",
    "Villa Serenity": "Galle Heritage Villa",
    "Azure Estate": "Mirissa Oceanfront Retreat",
    "The Cliffside": "Tangalle Eco Pavilion",
    "global IT consulting company": "global luxury villa company",
    "worldwide": "across Sri Lanka"
}

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    for old_text, new_text in replacements.items():
        content = content.replace(old_text, new_text)
        
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Updated text content to Sri Lankan locales.")
