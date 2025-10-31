import base64
from io import BytesIO
from PIL import Image, ImageDraw
from pathlib import Path

TEMPLATE_PATH = Path(__file__).resolve().parent / "assets" / "blank-paper-log.png"
X0, X1 = 80, 980
ROWS = {"OFF":130, "SB":190, "DRIVE":250, "ON":310}

def hour_frac(dt): return dt.hour + dt.minute/60

def draw_day(day_segments):
    img = Image.open(TEMPLATE_PATH).convert("RGBA")
    draw = ImageDraw.Draw(img)
    px_per_hour = (X1 - X0) / 24
    for seg in day_segments:
        xs = X0 + px_per_hour * hour_frac(seg.start)
        xe = X0 + px_per_hour * hour_frac(seg.end)
        y = ROWS[seg.status]
        draw.line([(xs, y-18),(xs, y+18)], width=4, fill=(0,0,0,255))
        draw.line([(xs, y),(xe, y)], width=6, fill=(0,0,0,255))
    buf = BytesIO(); img.save(buf, "PNG")
    return base64.b64encode(buf.getvalue()).decode("ascii")
