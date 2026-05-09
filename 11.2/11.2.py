import os
from PIL import Image

if not os.path.exists("Новые фото"):
    os.mkdir("Новые фото")

for i, j, k in os.walk("."):
    for file in k:
        if file.endswith(".jpg") or file.endswith(".png"):
            image = Image.open(os.path.join(i, file))
            image.show()
            print("Файл:", file)
            print("Размер изображения равен: ", image.size)
            print("Формат изображения: ", image.format)
            print("Цветовая модель изображения: ", image.mode)