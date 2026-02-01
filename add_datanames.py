import re

file_path = r'd:\denis\Downloads\Criar APPS\CARDAPIO DIGITAL\index\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Pattern to find addItem calls in buttons and capture the name
# We look for onclick="addItem('Name', Price)"
# We want to append data-name="Name" if it's not already there.

# Regex explanation:
# (<button[^>]*?) -> Capture start of button tag
# onclick="addItem\('([^']+)',\s*[\d.]+\)" -> Match onclick with name capture
# ([^>]*>) -> Capture rest of tag
def replacement(match):
    prefix = match.group(1)
    name = match.group(2)
    suffix = match.group(3)
    
    # Check if data-name already exists to prevent duplicates
    if 'data-name=' in prefix or 'data-name=' in suffix:
        return match.group(0)
    
    return f'{prefix}onclick="addItem(\'{name}\', {match.group(3)}{suffix[:-1]} data-name="{name}"> '

# Simplified approach:
# Just find the onclick string and append data-name after it, inside the tag?
# It's safer to reconstruct the tag attributes if we can, but regex on HTML is fragile.
# Let's try a robust regex that matches the whole button tag if possible, or just the attribute part.

# Strategy: Replace `onclick="addItem('Name', price)"` with `onclick="addItem('Name', price)" data-name="Name"`
# This works regardless of where it is in the tag, as long as it's inside the tag.
# We assume the onclick attribute value is properly quoted with double quotes as seen in the file.

pattern = r'onclick="addItem\(\'([^\']+)\',\s*([\d.]+)\)"'

def sub_callback(match):
    name = match.group(1)
    price = match.group(2)
    return f'onclick="addItem(\'{name}\', {price})" data-name="{name}"'

new_content = re.sub(pattern, sub_callback, content)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Added data-name attributes to buttons.")
