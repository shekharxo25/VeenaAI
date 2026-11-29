"""Contact sheet: python3 -I sheet.py out.png cols scale img1.png img2.png ... (labels from file names)."""
import sys
from PIL import Image, ImageDraw
out, cols, scale = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
files = sys.argv[4:]
ims = [Image.open(f).convert('RGB') for f in files]
w = int(max(i.width for i in ims) * scale); h = int(max(i.height for i in ims) * scale)
rows = (len(ims) + cols - 1) // cols
pad, lab = 16, 22
sheet = Image.new('RGB', (cols * (w + pad) + pad, rows * (h + pad + lab) + pad), (201, 205, 202))
d = ImageDraw.Draw(sheet)
for n, (f, im) in enumerate(zip(files, ims)):
    r, c = divmod(n, cols)
    x = pad + c * (w + pad); y = pad + r * (h + pad + lab)
    sheet.paste(im.resize((int(im.width * scale), int(im.height * scale))), (x, y + lab))
    d.text((x, y + 4), f.split('/')[-1].replace('.png', ''), fill=(23, 25, 26))
sheet.save(out)
print(out, sheet.size)
