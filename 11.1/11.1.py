import os
from PIL import Image, ImageEnhance

if not os.path.exists("Пять новых фото"):
    os.mkdir("Пять новых фото")

for i, j, k in os.walk("."):
    for file in k:
        if file.endswith(".jpg"):
            img = Image.open(os.path.join(i, file))
            enhancer = ImageEnhance.Contrast(img)
            result = enhancer.enhance(1.5)
            result.save(f"Пять новых фото/new_{file}")