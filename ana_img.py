
from PIL import Image
im = Image.open(r".tmp-collage.jpg").convert("RGB")
q = im.crop((0, 60, 682, 300)).resize((1364, 480), Image.LANCZOS)
q.save(r".tmp-side.png")
print(q.size)
