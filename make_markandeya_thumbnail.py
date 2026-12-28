from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import os

SRC = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/bad9ecfd-bf1e-46c4-836a-efcbd109f722/mark_scene_1_1798462924689.jpg"
OUT = "/home/antigravity/harrythehaunted-collab/ai-content-generator/markandeya_thumbnail_9x16.jpg"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def make_thumbnail():
    img = Image.open(SRC).convert("RGBA")
    # Center-crop & resize to exact 1080x1920
    tw, th = 1080, 1920
    iw, ih = img.size
    scale = max(tw / iw, th / ih)
    nw, nh = int(iw * scale), int(ih * scale)
    img = img.resize((nw, nh), Image.Resampling.LANCZOS)
    left = (nw - tw) // 2
    top = (nh - th) // 2
    img = img.crop((left, top, left + tw, top + th))

    # Cinematic contrast & saturation boost
    img = ImageEnhance.Contrast(img).enhance(1.18)
    img = ImageEnhance.Color(img).enhance(1.22)
    img = ImageEnhance.Brightness(img).enhance(0.92)

    # Top and bottom dark gradient overlays so text pops ultra-clearly
    overlay = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    draw_ov = ImageDraw.Draw(overlay)
    for y in range(620):
        alpha = int(215 * (1 - y / 620) ** 1.4)
        draw_ov.line([(0, y), (tw, y)], fill=(8, 6, 12, alpha))
    for y in range(th - 560, th):
        p = (y - (th - 560)) / 560
        alpha = int(230 * (p ** 1.2))
        draw_ov.line([(0, y), (tw, y)], fill=(8, 6, 12, alpha))

    img = Image.alpha_composite(img, overlay)
    draw = ImageDraw.Draw(img)

    def draw_centered_text(text, y, font, fill, stroke_fill=(0, 0, 0, 255), stroke_width=8):
        bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke_width)
        w = bbox[2] - bbox[0]
        x = (tw - w) // 2
        draw.text((x + 4, y + 6), text, font=font, fill=(0, 0, 0, 170))
        draw.text((x, y), text, font=font, fill=fill, stroke_width=stroke_width, stroke_fill=stroke_fill)

    # 1. Top Channel Badge: PAURANIK HARRY • @pauranikharry
    f_badge = ImageFont.truetype(FONT_BOLD, 38)
    badge_text = "PAURANIK HARRY  •  @pauranikharry"
    bb = draw.textbbox((0, 0), badge_text, font=f_badge)
    bw, bh = bb[2] - bb[0], bb[3] - bb[1]
    px, py = 38, 18
    bx1 = (tw - (bw + px * 2)) // 2
    by1 = 78
    bx2 = bx1 + bw + px * 2
    by2 = by1 + bh + py * 2
    draw.rounded_rectangle([bx1, by1, bx2, by2], radius=40, fill=(20, 12, 4, 215), outline=(255, 200, 55, 255), width=4)
    draw.text((bx1 + px, by1 + py - 4), badge_text, font=f_badge, fill=(255, 212, 70, 255))

    # 2. Main Hook Title at Top
    f_title = ImageFont.truetype(FONT_BOLD, 96)
    f_sub = ImageFont.truetype(FONT_BOLD, 88)
    draw_centered_text("MARKANDEYA", 205, f_title, (255, 255, 255, 255), stroke_width=10)
    draw_centered_text("RISHI", 310, f_title, (255, 215, 70, 255), stroke_width=10)

    # 3. Bottom Viral Hook
    f_hook = ImageFont.truetype(FONT_BOLD, 86)
    f_tag = ImageFont.truetype(FONT_BOLD, 42)
    draw_centered_text("AMAR KAISE", 1500, f_hook, (255, 255, 255, 255), stroke_width=10)
    draw_centered_text("HUE?", 1600, f_sub, (255, 65, 50, 255), stroke_width=10)

    # Accent line
    draw.rounded_rectangle([240, 1730, 840, 1738], radius=4, fill=(255, 205, 60, 255))
    draw_centered_text("YAMRAJ KO HARANE KI GUPT KATHA", 1762, f_tag, (255, 224, 130, 255), stroke_width=5)

    # Subtle outer golden border for premium poster finish
    draw.rectangle([18, 18, tw - 18, th - 18], outline=(255, 200, 65, 160), width=4)

    img.convert("RGB").save(OUT, quality=94)
    print(f"Saved thumbnail: {OUT}")

if __name__ == "__main__":
    make_thumbnail()
