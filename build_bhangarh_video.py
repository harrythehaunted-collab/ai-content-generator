import asyncio
import math
import os
import random
import struct
import subprocess
import wave
import edge_tts
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

ARTIFACT_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/bad9ecfd-bf1e-46c4-836a-efcbd109f722"
WORK_DIR = "/home/antigravity/harrythehaunted-collab/ai-content-generator"

BG_AUDIO = os.path.join(WORK_DIR, "bhangarh_audio.wav")
MIXED_AUDIO = os.path.join(WORK_DIR, "bhangarh_audio_with_vo.m4a")
ASS_PATH = os.path.join(WORK_DIR, "bhangarh_subtitles.ass")
OUTPUT_VIDEO = os.path.join(WORK_DIR, "bhangarh_fort_horror_9x16_60s.mp4")
THUMB_OUT = os.path.join(WORK_DIR, "bhangarh_thumbnail_9x16.jpg")
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# Reuse our atmospheric dark horror stills for maximum photorealistic quality
IMAGES = [
    os.path.join(ARTIFACT_DIR, "horror_scene_4_1798390269519.jpg"),  # dark flickering hallway/corridor
    os.path.join(ARTIFACT_DIR, "pauranik_scene_3_1798458791396.jpg"), # ancient misty fort/temple night
    os.path.join(ARTIFACT_DIR, "horror_scene_3_1798390266378.jpg"),  # terrified face + dark ajar door
    os.path.join(ARTIFACT_DIR, "horror_scene_5_1798390268013.jpg"),  # ghostly reflection in shadows
    os.path.join(ARTIFACT_DIR, "horror_scene_2_1798390266734.jpg"),  # trembling hand in darkness
    os.path.join(ARTIFACT_DIR, "horror_scene_6_1798390272059.jpg"),  # haunting eyes in deep shadow
]

VOICE = "hi-IN-MadhurNeural"

LINES = [
    (0.4,  "भारत की एक ऐसी रहस्यमयी जगह... जहाँ सूर्यास्त के बाद रुकना सरकार ने भी मना किया है। भानगढ़ का किला।"),
    (10.4, "कहते हैं, आज भी यहाँ के खंडहरों में कोई इंसान नहीं... सिर्फ़ सदियों पुरानी आत्माएँ भटकती हैं।"),
    (20.4, "लोक कथा के अनुसार, एक तांत्रिक के काले जादू और श्राप ने... एक ही रात में पूरा शहर उजाड़ दिया था।"),
    (30.4, "स्थानीय लोगों का दावा है कि रात होते ही यहाँ से अजीब चीखें... और घुंघरुओं की आवाज़ें सुनाई देती हैं।"),
    (40.4, "कई लोगों ने डर के मारे छत डालने की कोशिश की... लेकिन आज तक किसी भी घर की छत टिक नहीं पाई।"),
    (50.3, "सवाल ये है... क्या ये सिर्फ़ अफवाह है, या सच में कोई ताकत वहाँ रहती है? फ़ॉलो करें द हॉन्टेड हैरी।"),
]

ASS_CONTENT = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,66,&H00FFFFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,1,0,1,6,4,2,80,80,335,1
Style: RedHook,DejaVu Sans,76,&H003333FF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,2,0,1,7,5,2,70,70,345,1
Style: Tag,DejaVu Sans,40,&H003333FF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,3,0,1,4,2,8,60,60,145,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,0:00:00.20,0:00:59.60,Tag,,0,0,0,,{\\fad(200,300)}● BANNED AFTER SUNSET • BHANGARH
Dialogue: 0,0:00:00.30,0:00:05.00,RedHook,,0,0,0,,{\\fad(150,150)}SURYAST KE BAAD\\NJAANA MANA HAI!
Dialogue: 0,0:00:05.00,0:00:09.80,Default,,0,0,0,,{\\fad(150,200)}Bharat ki sabse rahsyamayi\\Njagah — {\\c&H003333FF&}BHANGARH FORT.{\\c&H00FFFFFF&}
Dialogue: 0,0:00:10.30,0:00:15.20,Default,,0,0,0,,{\\fad(200,150)}Yahan ke khandharon mein\\Nkoi insaan nahi...
Dialogue: 0,0:00:15.20,0:00:19.80,RedHook,,0,0,0,,{\\fad(150,200)}SIRF AATMAYEN\\NBHATKTI HAIN!
Dialogue: 0,0:00:20.30,0:00:25.20,Default,,0,0,0,,{\\fad(200,150)}Ek tantrik ke shraap ne...
Dialogue: 0,0:00:25.20,0:00:29.80,Default,,0,0,0,,{\\fad(150,200)}...ek hi raat mein\\Npoora shahar {\\c&H003333FF&}ujaad diya.{\\c&H00FFFFFF&}
Dialogue: 0,0:00:30.30,0:00:35.20,Default,,0,0,0,,{\\fad(200,150)}Raat hote hi yahan se\\Najeeb cheekhein...
Dialogue: 0,0:00:35.20,0:00:39.80,RedHook,,0,0,0,,{\\fad(150,200)}AUR GHUNGHRUON KI\\NAAWAZ AATI HAI!
Dialogue: 0,0:00:40.30,0:00:45.20,Default,,0,0,0,,{\\fad(200,150)}Logon ne chhat daalne\\Nki koshish ki...
Dialogue: 0,0:00:45.20,0:00:49.80,Default,,0,0,0,,{\\fad(150,200)}...par aaj tak koi chhat\\N{\\c&H003333FF&}tik nahi paayi!{\\c&H00FFFFFF&}
Dialogue: 0,0:00:50.20,0:00:55.50,RedHook,,0,0,0,,{\\fad(100,150)}AFWAAH YA SACH?\\NAAP KYA MAANTE HO?
Dialogue: 0,0:00:55.50,0:00:59.60,Default,,0,0,0,,{\\fad(150,400)}Follow karein\\N{\\c&H003333FF&}THE HAUNTED HARRY.{\\c&H00FFFFFF&}
"""

def generate_horror_audio():
    sr = 44100
    dur = 60.0
    n = int(sr * dur)
    random.seed(666)
    samples = [0.0] * n

    for i in range(n):
        t = i / sr
        tension = min(1.0, t / 50.0)
        lfo = 0.5 + 0.5 * math.sin(2.0 * math.pi * 0.12 * t)
        drone = (
            0.24 * math.sin(2.0 * math.pi * 36.7 * t)
            + 0.18 * math.sin(2.0 * math.pi * (40.5 + 1.5 * math.sin(0.09 * t)) * t)
            + 0.08 * math.sin(2.0 * math.pi * 55.0 * t) * lfo
        )
        shimmer = (0.015 + 0.04 * tension) * math.sin(2.0 * math.pi * (587.33 + 5.0 * math.sin(0.22 * t)) * t)
        wind = (random.random() * 2.0 - 1.0) * (0.03 + 0.035 * lfo)
        samples[i] = drone + shimmer + wind

    # Distant eerie metallic fort bell at 0.3s, 20s, 40s
    for tb in [0.3, 20.0, 40.0]:
        s_idx = int(tb * sr)
        for j in range(int(3.5 * sr)):
            if s_idx + j < n:
                dt = j / sr
                env = math.exp(-dt * 1.4)
                samples[s_idx + j] += 0.32 * env * (
                    0.6 * math.sin(2.0 * math.pi * 246.9 * dt)
                    + 0.4 * math.sin(2.0 * math.pi * 311.1 * dt)
                )

    # Accelerating heartbeat
    bt = 6.0
    while bt < 58.0:
        amp = 0.32 if bt < 25.0 else (0.44 if bt < 45.0 else 0.58)
        for off, freq, gain in [(0.0, 56.0, 1.0), (0.22, 46.0, 0.65)]:
            s_idx = int((bt + off) * sr)
            for j in range(int(0.20 * sr)):
                if 0 <= s_idx + j < n:
                    dt = j / sr
                    env = math.exp(-dt * 18.0) * math.sin(min(math.pi / 2, dt * 80.0))
                    samples[s_idx + j] += amp * gain * env * math.sin(2.0 * math.pi * freq * dt)
        bt += 1.1 if bt < 25.0 else (0.82 if bt < 45.0 else 0.58)

    # Sub-boom impact at 50s
    boom_s = int(50.0 * sr)
    for j in range(int(2.5 * sr)):
        if boom_s + j < n:
            dt = j / sr
            env = math.exp(-dt * 1.7)
            f = 62.0 * math.exp(-dt * 0.9) + 28.0
            samples[boom_s + j] += 0.68 * env * math.sin(2.0 * math.pi * f * dt)

    fade_in, fade_out = int(0.4 * sr), int(1.2 * sr)
    for i in range(fade_in):
        samples[i] *= i / fade_in
    for i in range(fade_out):
        samples[n - 1 - i] *= i / fade_out

    peak = max(abs(x) for x in samples) or 1.0
    scale = 0.88 / peak
    with wave.open(BG_AUDIO, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        frames = bytearray()
        for s in samples:
            frames.extend(struct.pack("<h", int(max(-1.0, min(1.0, s * scale)) * 32767)))
        wf.writeframes(frames)
    print(f"Generated {BG_AUDIO}")

async def gen_voiceover():
    files = []
    for i, (t_start, text) in enumerate(LINES):
        out_mp3 = os.path.join(WORK_DIR, f"bvo_{i+1}.mp3")
        if os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 1024:
            print(f"Reusing {out_mp3}")
            files.append((t_start, out_mp3))
            continue
        for attempt in range(4):
            try:
                comm = edge_tts.Communicate(text, VOICE, rate="-10%", pitch="-8Hz")
                await comm.save(out_mp3)
                print(f"Generated {out_mp3}")
                break
            except Exception as e:
                print(f"Retry {attempt+1} for bvo_{i+1}: {e}")
                await asyncio.sleep(2.0)
        else:
            raise RuntimeError(f"Failed bvo_{i+1}")
        files.append((t_start, out_mp3))
        await asyncio.sleep(1.5)
    return files

def mix_audio(files):
    inputs = ["-i", BG_AUDIO]
    filter_parts = ["[0:a]volume=0.56[bg]"]
    mix_labels = ["[bg]"]
    for i, (t_start, path) in enumerate(files):
        inputs.extend(["-i", path])
        delay_ms = int(t_start * 1000)
        filter_parts.append(
            f"[{i+1}:a]adelay={delay_ms}|{delay_ms},volume=1.55,"
            f"aecho=0.8:0.85:65:0.18[v{i+1}]"
        )
        mix_labels.append(f"[v{i+1}]")
    filter_parts.append(
        f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:dropout_transition=0:normalize=0,"
        f"alimiter=limit=0.95[outa]"
    )
    subprocess.run([
        "ffmpeg", "-y", *inputs,
        "-filter_complex", ";".join(filter_parts),
        "-map", "[outa]", "-t", "60",
        "-c:a", "aac", "-b:a", "192k",
        MIXED_AUDIO
    ], check=True)
    print(f"Mixed audio saved: {MIXED_AUDIO}")

def render_video():
    with open(ASS_PATH, "w", encoding="utf-8") as f:
        f.write(ASS_CONTENT)

    clip_paths = []
    zoom_exprs = [
        "zoompan=z='min(zoom+0.00055,1.16)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1080x1920:fps=30",
        "zoompan=z='if(lte(zoom,1.0),1.15,max(1.0,zoom-0.00048))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.0006,1.18)':x='iw/2-(iw/zoom/2)':y='ih/3-(ih/zoom/3)':d=300:s=1080x1920:fps=30",
        "zoompan=z='if(lte(zoom,1.0),1.15,max(1.0,zoom-0.0005))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.0006,1.17)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.00075,1.22)':x='iw/2-(iw/zoom/2)':y='ih*0.58-(ih/zoom*0.58)':d=300:s=1080x1920:fps=30",
    ]
    for i, img in enumerate(IMAGES):
        clip = os.path.join(WORK_DIR, f"bclip_{i+1}.mp4")
        clip_paths.append(clip)
        vf = (
            f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
            f"{zoom_exprs[i]},"
            f"eq=contrast=1.10:brightness=-0.06:saturation=0.72,"
            f"vignette=PI/4.2,"
            f"fade=t=in:st=0:d=0.35,fade=t=out:st=9.65:d=0.35"
        )
        print(f"Rendering bclip {i+1}/6...")
        subprocess.run([
            "ffmpeg", "-y", "-loop", "1", "-i", img,
            "-vf", vf, "-t", "10",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "fast", "-crf", "22",
            clip
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    concat_list = os.path.join(WORK_DIR, "bclips.txt")
    with open(concat_list, "w") as f:
        for c in clip_paths:
            f.write(f"file '{c}'\n")

    print("Rendering final Bhangarh Fort 60s 9:16 horror MP4...")
    subprocess.run([
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", concat_list,
        "-i", MIXED_AUDIO,
        "-vf", f"ass={ASS_PATH}",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "medium", "-crf", "21",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest", "-movflags", "+faststart",
        OUTPUT_VIDEO
    ], check=True)
    print(f"DONE! Saved: {OUTPUT_VIDEO}")

def make_thumbnail():
    tw, th = 1080, 1920
    img = Image.open(IMAGES[1]).convert("RGBA")
    iw, ih = img.size
    scale = max(tw / iw, th / ih)
    nw, nh = int(iw * scale), int(ih * scale)
    img = img.resize((nw, nh), Image.Resampling.LANCZOS)
    img = img.crop(((nw - tw) // 2, (nh - th) // 2, (nw + tw) // 2, (nh + th) // 2))
    img = ImageEnhance.Contrast(img).enhance(1.22)
    img = ImageEnhance.Color(img).enhance(0.68)
    img = ImageEnhance.Brightness(img).enhance(0.82)

    ov = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    d_ov = ImageDraw.Draw(ov)
    for y in range(600):
        d_ov.line([(0, y), (tw, y)], fill=(10, 0, 4, int(225 * (1 - y / 600) ** 1.3)))
    for y in range(th - 560, th):
        p = (y - (th - 560)) / 560
        d_ov.line([(0, y), (tw, y)], fill=(10, 0, 4, int(235 * p ** 1.2)))
    img = Image.alpha_composite(img, ov)
    draw = ImageDraw.Draw(img)

    def d_text(text, y, font, fill, stroke_w=10):
        bb = draw.textbbox((0, 0), text, font=font, stroke_width=stroke_w)
        x = (tw - (bb[2] - bb[0])) // 2
        draw.text((x + 5, y + 7), text, font=font, fill=(0, 0, 0, 180))
        draw.text((x, y), text, font=font, fill=fill, stroke_width=stroke_w, stroke_fill=(0, 0, 0, 255))

    f_badge = ImageFont.truetype(FONT_BOLD, 36)
    bt = "THE HAUNTED HARRY  •  @thehaunted_harry"
    bb = draw.textbbox((0, 0), bt, font=f_badge)
    bw, bh = bb[2] - bb[0], bb[3] - bb[1]
    bx1, by1 = (tw - (bw + 72)) // 2, 82
    draw.rounded_rectangle([bx1, by1, bx1 + bw + 72, by1 + bh + 36], radius=40, fill=(20, 4, 6, 225), outline=(255, 55, 55, 255), width=4)
    draw.text((bx1 + 36, by1 + 14), bt, font=f_badge, fill=(255, 95, 95, 255))

    d_text("BHANGARH", 215, ImageFont.truetype(FONT_BOLD, 108), (255, 255, 255, 255), 11)
    d_text("FORT", 335, ImageFont.truetype(FONT_BOLD, 108), (255, 55, 50, 255), 11)
    d_text("RAAT KO RUKNA", 1495, ImageFont.truetype(FONT_BOLD, 78), (255, 255, 255, 255), 10)
    d_text("MANA HAI!", 1595, ImageFont.truetype(FONT_BOLD, 98), (255, 55, 50, 255), 11)
    draw.rounded_rectangle([240, 1735, 840, 1743], radius=4, fill=(255, 55, 50, 255))
    d_text("RAHSYAMAYI HORROR PLACE", 1768, ImageFont.truetype(FONT_BOLD, 42), (255, 220, 210, 255), 5)
    draw.rectangle([18, 18, tw - 18, th - 18], outline=(255, 55, 50, 180), width=4)

    img.convert("RGB").save(THUMB_OUT, quality=94)
    print(f"Saved thumbnail: {THUMB_OUT}")

async def main():
    generate_horror_audio()
    files = await gen_voiceover()
    mix_audio(files)
    render_video()
    make_thumbnail()

if __name__ == "__main__":
    asyncio.run(main())
