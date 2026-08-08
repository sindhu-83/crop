import os
import requests

# folder path
folder = "static/images"
os.makedirs(folder, exist_ok=True)

# farm image url
url = "https://images.unsplash.com/photo-1500382017468-9049fed747ef"

# save location
path = os.path.join(folder, "farm.jpg")

# download image
r = requests.get(url)

with open(path, "wb") as f:
    f.write(r.content)

print("farm.jpg downloaded successfully!")