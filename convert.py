import re
import json

def convert_js_to_json(filepath, prefix_to_remove):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    content = content.replace(prefix_to_remove, '').strip()
    if content.endswith(';'):
        content = content[:-1]
    
    # safer regex for keys
    content = re.sub(r'(?m)^\s*([a-zA-Z0-9_]+)\s*:', r'"\1":', content)
    content = re.sub(r'{\s*([a-zA-Z0-9_]+)\s*:', r'{"\1":', content)
    content = re.sub(r',\s*([a-zA-Z0-9_]+)\s*:', r',"\1":', content)
    
    # remove trailing commas
    content = re.sub(r',\s*([\]}])', r'\1', content)
    
    try:
        return json.loads(content)
    except Exception as e:
        print(f"Error parsing {filepath}: {e}")
        return None

team_data = convert_js_to_json('team_data.js', 'const teamData = ')
if team_data:
    with open('team_data.json', 'w', encoding='utf-8') as f:
        json.dump(team_data, f, ensure_ascii=False, indent=2)
    print("team_data.json created.")
