
with open('new_tabs_content.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Extract the HTML part
start_marker = "<!-- HTML_START -->"
end_marker = "<!-- HTML_END -->"
start_idx = content.find(start_marker) + len(start_marker)
end_idx = content.find(end_marker)
new_html = content[start_idx:end_idx].strip()

with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

target_str = "    <!-- Acréscimos Template -->"
if target_str in index_html:
    new_index_html = index_html.replace(target_str, new_html + "\n\n" + target_str)
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(new_index_html)
    print("Content inserted successfully.")
else:
    print("Target string not found in index.html")
