"""Deny Everything: The Cat on the Keyboard.

One-frame gag, built as a photo composite. The base is a real
freely licensed photograph (see README for the credit): a grey cat
sprawled behind a keyboard, one paw still planted on the keys,
squinting at whoever just walked in. The blank monitor behind the
cat gets the evidence composited onto it: a glowing mail window
full of key-mash gibberish addressed to the boss, already stamped
SENT. The cat, clearly, had nothing to do with it.

Writes /output/entry.png (falling back to ./entry.png locally),
at most 1024 px on a side and under the 1 MiB gate.
"""

import io
import os

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PHOTO = os.path.join(HERE, "assets", "cat-desk.jpg")
SANS = os.path.join(HERE, "assets", "DejaVuSans-Bold.ttf")
MONO = os.path.join(HERE, "assets", "DejaVuSansMono-Bold.ttf")

# Crop of the source photo (1280x960): keep the monitor, the whole
# cat and the keyboard, drop the desk clutter at both edges.
CROP = (95, 0, 1195, 888)
# Inner glass of the monitor, in source-photo coordinates.
SCREEN = (264, 4, 836, 410)

GIBBERISH = [
    "asdfghjkl;qwertyuiop",
    "zxcvbnm,,,,,,,,,,,",
    ";;;;ppppooooiiiiuuu",
    "qwerty asdf zxcv qwe",
    "lllllllllllllllllllll",
    "0987654321 asdfghjk",
]

MAX_BYTES = 1_048_576


def font(path, size):
    return ImageFont.truetype(path, size)


def draw_screen(width, height):
    """The glowing mail window that fills the monitor glass."""
    scr = Image.new("RGB", (width, height), (6, 24, 30))
    d = ImageDraw.Draw(scr)

    # Title bar with window dots and the worst possible recipient.
    d.rectangle([0, 0, width, 46], fill=(15, 50, 64))
    for i, colour in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([14 + i * 26, 15, 30 + i * 26, 31], fill=colour)
    d.text((102, 10), "To: BOSS", font=font(SANS, 26), fill=(238, 246, 249))
    d.text((width - 16, 12), "03:47", font=font(MONO, 24),
           fill=(150, 200, 215), anchor="ra")

    # Key-mash body, alternating glow colours like a lit terminal.
    body = font(MONO, 28)
    for i, line in enumerate(GIBBERISH):
        colour = (135, 255, 185) if i % 2 == 0 else (205, 238, 255)
        d.text((18, 64 + i * 40), line, font=body, fill=colour)
    return scr


def draw_stamp():
    """A red SENT stamp, tilted, big enough to read at thumbnail size."""
    stamp = Image.new("RGBA", (300, 108), (0, 0, 0, 0))
    d = ImageDraw.Draw(stamp)
    d.rounded_rectangle([6, 6, 294, 102], radius=13,
                        outline=(255, 48, 48, 240), width=9)
    d.text((150, 54), "SENT", font=font(SANS, 66),
           fill=(255, 48, 48, 240), anchor="mm")
    return stamp.rotate(9, expand=True, resample=Image.BICUBIC)


def build():
    src = Image.open(PHOTO).convert("RGB")
    frame = src.crop(CROP)
    frame = frame.resize((1024, int(1024 * frame.height / frame.width)))
    w, h = frame.size
    sx = w / (CROP[2] - CROP[0])
    sy = h / (CROP[3] - CROP[1])

    def px(v):
        return int((v - CROP[0]) * sx)

    def py(v):
        return int((v - CROP[1]) * sy)

    box = (px(SCREEN[0]), py(SCREEN[1]), px(SCREEN[2]), py(SCREEN[3]))
    frame.paste(draw_screen(box[2] - box[0], box[3] - box[1]), box[:2])

    # Stamp sits low on the screen, overlapping its bottom edge,
    # right where the cat's back starts. Evidence meets suspect.
    stamp = draw_stamp()
    frame.paste(stamp, (box[0] + 146, box[1] + 216), stamp)

    # Screen glow spilling onto the desk and the cat.
    glow = Image.new("L", (w, h), 0)
    ImageDraw.Draw(glow).rectangle(box, fill=70)
    glow = glow.filter(ImageFilter.GaussianBlur(45))
    teal = Image.new("RGB", (w, h), (30, 120, 110))
    frame = Image.composite(teal, frame, glow.point(lambda p: p // 3))

    frame = ImageEnhance.Color(frame).enhance(1.07)
    frame = ImageEnhance.Sharpness(frame).enhance(1.2)

    # Gentle vignette so the eye lands on cat, keys and screen.
    vig = Image.new("L", (w, h), 0)
    ImageDraw.Draw(vig).ellipse(
        [-w * 0.28, -h * 0.40, w * 1.28, h * 1.32], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(80))
    frame = Image.composite(frame, Image.new("RGB", (w, h), (10, 7, 4)),
                            vig.point(lambda p: int(135 + 120 * p / 255)))
    return frame


def save_under_gate(frame):
    """Shrink in small steps until the PNG fits the 1 MiB gate."""
    img = frame
    while True:
        buf = io.BytesIO()
        img.save(buf, format="PNG", optimize=True)
        data = buf.getvalue()
        if len(data) <= MAX_BYTES or img.width <= 640:
            return data
        img = img.resize((int(img.width * 0.95), int(img.height * 0.95)))


def main():
    data = save_under_gate(build())
    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "wb") as fh:
            fh.write(data)
    except OSError:
        out = os.path.join(HERE, "entry.png")
        with open(out, "wb") as fh:
            fh.write(data)
    print(f"wrote {out} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
