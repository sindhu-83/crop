import requests
import os

folder = "static/images"
os.makedirs(folder, exist_ok=True)

images = {
    "rice.jpg": "https://upload.wikimedia.org/wikipedia/commons/6/6f/Rice_plants.jpg",
    "wheat.jpg": "https://upload.wikimedia.org/wikipedia/commons/6/6b/Wheat_close-up.JPG",
    "maize.jpg": "https://upload.wikimedia.org/wikipedia/commons/0/0a/Maize.jpg",
    "soybean.jpg": "https://upload.wikimedia.org/wikipedia/commons/8/81/Soybean.USDA.jpg"
}

for name, url in images.items():
    path = os.path.join(folder, name)
    r = requests.get(url)
    with open(path, "wb") as f:
        f.write(r.content)

print("Images downloaded successfully!")