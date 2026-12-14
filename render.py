"""Render the default stacked wordmark using Pillow with RAQM."""
from PIL import Image, ImageFont, ImageDraw
from pathlib import Path

root = Path(__file__).resolve().parent
layers = []
for line, size in [('ذى', 310), ('جرين روم', 420), ('كافيه', 230)]:
    font = ImageFont.truetype(str(root/'fonts/Zumurud_Regular.otf'), size)
    mask = Image.new('L', (4000, 1200))
    ImageDraw.Draw(mask).text((2000,600), line, font=font, fill=255, anchor='mm', direction='rtl')
    layers.append(mask.crop(mask.getbbox()))
w = max(layer.width for layer in layers) + 120
out = Image.new('RGBA', (w, sum(layer.height for layer in layers)+180))
y = 60
for layer in layers:
    out.paste('black', ((w-layer.width)//2,y), layer)
    y += layer.height+30
out.save(root/'Zumurud.png')
