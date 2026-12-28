from PIL import Image, ImageDraw, ImageFont
import math

OUT = "/home/antigravity/harrythehaunted-collab/ai-content-generator/hardwork_harry_thumbnail_9x16.jpg"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def make_thumbnail():
    tw, th = 1080, 1920
    img = Image.new("RGBA", (tw, th), (6, 8, 18, 255))
    draw = ImageDraw.Draw(img)

    # Radial cyber-gold & deep electric-blue glow
    cx, cy = tw // 2, int(th * 0.48)
    for r in range(950, 0, -6):
        p = 1.0 - r / 950.0
        red = int(6 + 75 * (p ** 2.6))
        grn = int(8 + 52 * (p ** 2.2))
        blu = int(18 + 90 * (p ** 1.5))
        draw.ellipse([cx - r, cy - int(r * 1.25), cx + r, cy + int(r * 1.25)], fill=(red, grn, blu, 255))

    # Subtle glowing cyber grid
    for x in range(0, tw, 90):
        draw.line([(x, 0), (x, th)], fill=(255, 200, 60, 26), width=2)
    for y in range(0, th, 90):
        draw.line([(0, y), (tw, y)], fill=(255, 200, 60, 26), width=2)

    # Concentric energy rings around center
    for rad, alpha, width in [(260, 95, 5), (340, 65, 3), (430, 40, 2)]:
        draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], outline=(255, 208, 64, alpha), width=width)

    # Center glowing badge: 2026 / AI
    f_big_num = ImageFont.truetype(FONT_BOLD, 165)
    f_small = ImageFont.truetype(FONT_BOLD, 48)
    def draw_centered_text(text, y, font, fill, stroke_fill=(0, 0, 0, 255), stroke_width=8):
        bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke_width)
        w = bbox[2] - bbox[0]
        x = (tw - w) // 2
        draw.text((x + 5, y + 7), text, font=font, fill=(0, 0, 0, 175))
        draw.text((x, y), text, font=font, fill=fill, stroke_width=stroke_width, stroke_fill=stroke_fill)

    draw_centered_text("99%", cy - 135, f_big_num, (255, 68, 52, 255), stroke_width=12)
    draw_centered_text("FAIL IN 2026", cy + 65, f_small, (255, 224, 110, 255), stroke_width=6)

    # Top channel badge: HARDWORK HARRY • @hardwork_harry
    f_badge = ImageFont.truetype(FONT_BOLD, 36)
    badge_text = "HARDWORK HARRY  •  @hardwork_harry"
    bb = draw.textbbox((0, 0), badge_text, font=f_badge)
    bw, bh = bb[2] - bb[0], bb[3] - bb[1]
    px, py = 36, 18
    bx1 = (tw - (bw + px * 2)) // 2
    by1 = 95
    bx2 = bx1 + bw + px * 2
    by2 = by1 + bh + py * 2
    draw.rounded_rectangle([bx1, by1, bx2, by2], radius=40, fill=(14, 16, 30, 230), outline=(255, 205, 55, 255), width=4)
    draw.text((bx1 + px, by1 + py - 4), badge_text, font=f_badge, fill=(255, 212, 70, 255))

    # Top main hook
    f_title = ImageFont.truetype(FONT_BOLD, 92)
    draw_centered_text("AI KE ZAMANE", 250, f_title, (255, 255, 255, 255), stroke_width=10)
    draw_centered_text("MEIN JEETO!", 365, f_title, (255, 210, 60, 255), stroke_width=10)

    # Bottom hook
    f_hook = ImageFont.truetype(FONT_BOLD, 82)
    f_tag = ImageFont.truetype(FONT_BOLD, 42)
    draw_centered_text("3 GOLDEN", 1420, f_hook, (255, 255, 255, 255), stroke_width=10)
    draw_centered_text("RULES", 1525, ImageFont.truetype(FONT_BOLD, 108), (255, 210, 60, 255), stroke_width=11)

    draw.rounded_rectangle([240, 1690, 840, 1698], radius=4, fill=(255, 205, 60, 255))
    draw_centered_text("STOP BEING AVERAGE  •  START NOW", 1728, f_tag, (220, 235, 255, 255), stroke_width=5)

    # Crisp outer border
    draw.rectangle([18, 18, tw - 18, th - 18], outline=(255, 205, 60, 180), width=4)

    img.convert("RGB").save(OUT, quality=94)
    print(f"Saved thumbnail: {OUT}")

if __name__ == "__main__":
    make_thumbnail()
