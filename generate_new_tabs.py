
data = """
Pastéis Doces (Clássicos): 
Sabor,Médio (R$),Grande (R$) 
Banana / Doce de Leite / Mussarela,"16,00","23,00" 
Mesclado,"16,50","24,50" 
Chocolate com Confete,"18,50","27,50" 
Charge,"16,50","25,00" 
Sonho de Valsa Chocolate ao Leite,"18,50","28,00" 
Sonho de Valsa Chocolate Branco,"17,50","26,50" 
Sonho de Valsa Chocolate Mesclado,"18,00","27,50" 
Ouro Branco Chocolate ao Leite,"18,50","28,00" 
Ouro Branco Chocolate Branco,"17,50","26,50" 
Ouro Branco Chocolate Mesclado,"18,50","27,50" 
Prestígio (Choc. ao Leite / Flocos de Coco),"18,50","28,00" 
Prestígio (Choc. Branco / Flocos de Coco),"17,50","26,50" 
Floresta Negra (Flocos de Coco e Cerejas),"19,00","28,50" 

Pastéis Doces (Morango e Especiais): 
Sabor,Médio (R$),Grande (R$) 
Leite Ninho Original com Morango,"25,50","37,00" 
Leite Ninho com Nutella e Morango,"27,50","41,50" 
Nutella com Morango,"27,00","38,50" 
Chocolate ao Leite com Morango,"21,50","32,50" 
Chocolate Branco com Morango,"20,00","30,00" 
Mesclado com Morango,"20,50","29,00" 
Chocolate com Confete e Morango,"22,50","32,00" 
Leite Ninho Original,"21,50","32,50" 
Nutella Original,"23,50","34,50" 
Leite Ninho com Nutella,"24,00","35,50" 
Leite Ninho Original + Kinder Bueno White,"29,00","43,00" 
Leite Ninho Original + Nutella + Kinder Bueno White,"31,00","45,00" 
Nutella + Kinder Bueno White,"28,00","41,00" 
Leite Ninho Original + Ferrero Rocher,"31,00","45,00" 
Leite Ninho Original + Nutella + Ferrero Rocher,"33,00","48,00" 
Nutella + Ferrero Rocher,"30,00","43,00"
"""

import re

def parse_price(price_str):
    return float(price_str.replace('"', '').replace(',', '.'))

sections = data.strip().split('\n\n')

html_output = ""
tabs_output = ""
tab_ids = []

for section in sections:
    lines = section.strip().split('\n')
    title_line = lines[0].strip().replace(':', '')
    
    # Custom ID generation
    if "Clássicos" in title_line:
        tab_id = "doces-classicos"
        category_name = "Doces Clássicos"
    elif "Morango" in title_line:
        tab_id = "doces-especiais"
        category_name = "Doces Especiais"
    else:
        category_name = title_line
        tab_id = category_name.lower().replace(' ', '-')
    
    tab_ids.append(tab_id)
    
    # Generate HTML for content
    html_output += f'    <!-- {category_name} -->\n'
    html_output += f'    <div id="{tab_id}" class="tab-content">\n'
    html_output += f'        <h2 class="categoria">{title_line}</h2>\n'
    html_output += f'        <p style="text-align:center; font-style:italic; color:#666; margin-bottom:20px;">Deliciosas opções de {category_name}!</p>\n\n'
    
    # Process items (skip header line)
    for line in lines[2:]:
        if not line.strip(): continue
        
        # Regex to capture: Name, "PriceM", "PriceL"
        # Adjusted regex to be more robust for names with parentheses
        match = re.match(r'(.+?),"([\d,]+)","([\d,]+)"', line)
        if match:
            name = match.group(1).strip()
            price_m_str = match.group(2)
            price_l_str = match.group(3)
            
            price_m = parse_price(price_m_str)
            price_l = parse_price(price_l_str)
            
            html_output += '        <div class="item">\n'
            html_output += f'            <div class="item-info"><h3>{name}</h3></div>\n'
            html_output += '            <div class="botoes-precos">\n'
            
            # Button Medium
            item_name_m = f"{name} (M)"
            html_output += f'                <button class="btn-add" onclick="addItem(\'{item_name_m}\', {price_m:.2f})" data-name="{item_name_m}">MÉDIO <span class="price">R$ {price_m_str}</span></button>\n'
            
            # Button Large
            item_name_l = f"{name} (G)"
            html_output += f'                <button class="btn-add" onclick="addItem(\'{item_name_l}\', {price_l:.2f})" data-name="{item_name_l}">GRANDE <span class="price">R$ {price_l_str}</span></button>\n'
            
            html_output += '            </div>\n'
            html_output += '        </div>\n'
            
    html_output += '    </div>\n\n'
    
    # Generate HTML for tab button
    tabs_output += f'        <button class="tab-btn" onclick="openTab(event, \'{tab_id}\')">{category_name}</button>\n'

with open('new_tabs_content.html', 'w', encoding='utf-8') as f:
    f.write("<!-- TABS_START -->\n")
    f.write(tabs_output)
    f.write("\n<!-- TABS_END -->\n")
    f.write("\n<!-- HTML_START -->\n")
    f.write(html_output)
    f.write("\n<!-- HTML_END -->\n")
    f.write("\n<!-- IDS_START -->\n")
    f.write(str(tab_ids))
    f.write("\n<!-- IDS_END -->\n")
