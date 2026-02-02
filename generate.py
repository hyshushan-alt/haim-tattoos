import os, json

image_folder = 'images'
data = []

for filename in os.listdir(image_folder):
    if filename.lower().endswith(('.jpg', '.png', '.jpeg')):
        parts = os.path.splitext(filename)[0].split('-')
        # פורמט: קטגוריה_שם_סטטוס.jpg
        if len(parts) >= 3:
            category = parts[0]
            status = parts[-1] # המילה האחרונה היא הסטטוס
            name = " ".join(parts[1:-1]) # כל מה שבאמצע הוא השם
            
            data.append({
                "filename": filename,
                "category": category,
                "name": name,
                "status": status
            })

js_content = f"const flashes = {json.dumps(data, indent=2)};"
with open('data.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

print(f"Done! Found {len(data)} flashes.")