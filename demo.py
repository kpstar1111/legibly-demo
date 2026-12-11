from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageOps
from legibly.pipeline import restore

with TemporaryDirectory() as folder:
    resized_path = Path(folder) / "handwriting.jpg"
    with Image.open("handwriting.jpg.jpg") as photo:
        image = ImageOps.exif_transpose(photo)
        image.thumbnail((1600, 1600))
        image.save(resized_path, quality=95)

    result = restore(str(resized_path))

print(result["text"])