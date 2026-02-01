import re
import os

file_path = r'd:\denis\Downloads\Criar APPS\CARDAPIO DIGITAL\index\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Define replacements
replacements = [
    (r'>Médio: R\$ ([0-9,]+)<', r'>MÉDIO <span class="price">R$ \1</span><'),
    (r'>Grande: R\$ ([0-9,]+)<', r'>GRANDE <span class="price">R$ \1</span><'),
    (r'>Adicionar: R\$ ([0-9,]+)<', r'>PEDIR <span class="price">R$ \1</span><'),
    (r'>Cheddar \(M\): R\$ ([0-9,]+)<', r'>CHEDDAR (M) <span class="price">R$ \1</span><'),
    (r'>Catupiry \(M\): R\$ ([0-9,]+)<', r'>CATUPIRY (M) <span class="price">R$ \1</span><'),
    (r'>G c/ Milho/Azeit: R\$ ([0-9,]+)<', r'>G C/ MILHO/AZEIT <span class="price">R$ \1</span><'),
]

for pattern, replacement in replacements:
    content = re.sub(pattern, replacement, content)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Updates applied successfully.")
