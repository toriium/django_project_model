"""Generates a simple book cover: a white page with the title in black, centered.

Used by seed_data.py; it needs no Django setup, so it can also be tried on its own:
    python gen_cover.py "Crime and Punishment"   # writes cover.png in the current folder
"""

import sys
import textwrap
from io import BytesIO

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 400, 600  # 2:3, the usual book proportion
FONT_SIZE = 36
CHARS_PER_LINE = 16  # wraps long titles so they fit the page width


def make_cover(title: str) -> bytes:
    """Returns the cover as PNG bytes."""
    image = Image.new("RGB", (WIDTH, HEIGHT), "white")
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default(size=FONT_SIZE)  # Pillow's bundled font, no font file needed

    text = textwrap.fill(title, width=CHARS_PER_LINE)
    # anchor "mm" places the middle of the text block on the given point: the center of the page
    draw.multiline_text((WIDTH / 2, HEIGHT / 2), text, fill="black", font=font, anchor="mm", align="center")

    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


if __name__ == "__main__":
    title = sys.argv[1] if len(sys.argv) > 1 else "Book Title"
    with open("cover.png", "wb") as f:
        f.write(make_cover(title))
    print("cover.png written")
