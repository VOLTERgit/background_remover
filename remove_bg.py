from transparent_background import Remover
from PIL import Image, ImageOps
import os

input_folder = r"C:\Users\chava\OneDrive\Desktop\back-remove\input"
output_folder = r"C:\Users\chava\OneDrive\Desktop\back-remove\output"

os.makedirs(output_folder, exist_ok=True)

remover = Remover(mode='base')

for filename in os.listdir(input_folder):

    if filename.lower().endswith(('.png', '.jpg', '.jpeg')):

        input_path = os.path.join(input_folder, filename)

        output_name = os.path.splitext(filename)[0] + ".png"
        output_path = os.path.join(output_folder, output_name)

        img = Image.open(input_path)

        # FIX PHONE ROTATION
        img = ImageOps.exif_transpose(img)

        out = remover.process(img)

        out.save(output_path)

        print(f"Done: {filename}")

print("ALL DONE")