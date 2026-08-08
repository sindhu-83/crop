import requests
import os

os.makedirs("static/images", exist_ok=True)

urls = {
    "rice":"https://upload.wikimedia.org/wikipedia/commons/6/6f/Rice_plants.jpg",
    "wheat":"https://upload.wikimedia.org/wikipedia/commons/6/6b/Wheat_close-up.JPG",
    "maize":"https://upload.wikimedia.org/wikipedia/commons/0/0a/Maize.jpg",
    "soybean":"https://upload.wikimedia.org/wikipedia/commons/8/81/Soybean.USDA.jpg"
}

for name,url in urls.items():
    img = requests.get(url).content
    with open(f"static/images/{name}.jpg","wb") as f:
        f.write(img)

print("Images downloaded successfully!")