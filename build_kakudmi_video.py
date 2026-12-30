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

IMAGES = [
    os.path.join(ARTIFACT_DIR, "kakudmi_scene_1_1798658567720.jpg"),
    os.path.join(ARTIFACT_DIR, "kakudmi_scene_2_1798658574266.jpg"),
    os.path.join(ARTIFACT_DIR, "kakudmi_scene_3_1798658568961.jpg"),
    os.path.join(ARTIFACT_DIR, "kakudmi_scene_4_1798658576482.jpg"),
    os.path.join(ARTIFACT_DIR, "kakudmi_scene_5_1798658571868.jpg"),
    os.path.join(ARTIFACT_DIR, "kakudmi_scene_6_1798658576411.jpg"),
]

BG_AUDIO = os.path.join(WORK_DIR, "kakudmi_audio.wav")
MIXED_AUDIO = os.path.join(WORK_DIR, "kakudmi_audio_with_vo.m4a")
ASS_PATH = os.path.join(WORK_DIR, "kakudmi_subtitles.ass")
OUTPUT_VIDEO = os.path.join(WORK_DIR, "kakudmi_time_dilation_9x16_2min.mp4")
THUMB_OUT = os.path.join(WORK_DIR, "kakudmi_thumbnail_9x16.jpg")
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

VOICE = "hi-IN-MadhurNeural"

# 6 scenes x 20 seconds = 120 seconds exact
LINES = [
    (0.6,   "क्या आप यकीन करेंगे... कि हमारे पुराणों में आज से हज़ारों साल पहले ही टाइम ट्रैवल और टाइम डाइलेशन की घटना लिखी जा चुकी थी? ये रहस्यमयी कहानी है राजा ककुद्मी और राजकुमारी रेवती की।"),
    (20.6,  "राजा ककुद्मी अपनी बेटी रेवती के लिए एक योग्य वर ढूँढ रहे थे। लेकिन धरती पर कोई भी राजकुमार उन्हें पसंद नहीं आया। इसलिए वह अपनी पुत्री को लेकर सीधे ब्रह्मलोक चले गए।"),
    (40.6,  "ब्रह्मलोक में पहुँचकर उन्होंने देखा कि ब्रह्मा जी गंधर्वों का संगीत सुन रहे थे। राजा ने विनम्रता से केवल कुछ मिनट इंतजार किया... और फिर अपनी समस्या सुनाई।"),
    (60.6,  "लेकिन तभी ब्रह्मा जी मुस्कुराए और एक चौंकाने वाला सत्य बताया। उन्होंने कहा — हे राजन, जिस समय को तुम केवल बीस मिनट समझ रहे हो... उस दौरान धरती पर सत्ताईस महायुग बीत चुके हैं।"),
    (80.6,  "राजा ककुद्मी का दिल दहल गया। जब वह वापस धरती पर लौटे... तो उनका पूरा राज्य, परिवार और मित्र सदियों पहले समाप्त हो चुके थे। यह विज्ञान के टाइम डाइलेशन का सबसे प्राचीन प्रमाण था।"),
    (100.6, "तब ब्रह्मा जी के आदेश से राजकुमारी रेवती का विवाह... द्वारका के बलशाली राजकुमार बलराम जी के साथ हुआ। ऐसे ही गुप्त पौराणिक रहस्यों के लिए फ़ॉलो करें पौराणिक हैरी।"),
]

ASS_CONTENT = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,64,&H00FFFFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,1,0,1,6,4,2,80,80,335,1
Style: GoldHook,DejaVu Sans,74,&H0033CFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,2,0,1,7,5,2,70,70,345,1
Style: Tag,DejaVu Sans,40,&H0044CCFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,3,0,1,4,2,8,60,60,145,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,0:00:00.20,0:01:59.50,Tag,,0,0,0,,{\\fad(300,400)}✦ PAURANIK HARRY • TIME TRAVEL RAHASYA ✦
Dialogue: 0,0:00:00.50,0:00:10.00,GoldHook,,0,0,0,,{\\fad(150,150)}PURANON MEIN LIKHA\\NTIME DILATION KA SACH!
Dialogue: 0,0:00:10.00,0:00:19.60,Default,,0,0,0,,{\\fad(150,200)}Yeh rahasyamayi kahani hai\\N{\\c&H0033CFFF&}RAJA KAKUDMI & REVATI{\\c&H00FFFFFF&} ki.
Dialogue: 0,0:00:20.50,0:00:30.20,Default,,0,0,0,,{\\fad(200,150)}Dharti par koi bhi\\Nyogya var nahi mila...
Dialogue: 0,0:00:30.20,0:00:39.60,GoldHook,,0,0,0,,{\\fad(150,200)}TOH WOH SEEDHE\\NBRAHMALOK CHALE GAYE!
Dialogue: 0,0:00:40.50,0:00:50.20,Default,,0,0,0,,{\\fad(200,150)}Brahma ji sangeet sun rahe the...
Dialogue: 0,0:00:50.20,0:00:59.60,Default,,0,0,0,,{\\fad(150,200)}Raja ne sirf {\\c&H0033CFFF&}KUCH MINUTE{\\c&H00FFFFFF&}\\Nintezar kiya.
Dialogue: 0,0:01:00.50,0:01:10.00,GoldHook,,0,0,0,,{\\fad(150,150)}JO TUMHARE LIYE\\N20 MINUTE THE...
Dialogue: 0,0:01:10.00,0:01:19.60,GoldHook,,0,0,0,,{\\fad(100,200)}DHARTI PAR 27 MAHAYUG\\NBEET CHUKE THE!
Dialogue: 0,0:01:20.50,0:01:30.20,Default,,0,0,0,,{\\fad(200,150)}Jab woh laute toh unka\\Npoora rajya {\\c&H0033CFFF&}mit chuka tha!{\\c&H00FFFFFF&}
Dialogue: 0,0:01:30.20,0:01:39.60,Default,,0,0,0,,{\\fad(150,200)}Yeh tha {\\c&H0033CFFF&}TIME DILATION{\\c&H00FFFFFF&}\\Nka pracheen pramaan.
Dialogue: 0,0:01:40.50,0:01:50.20,GoldHook,,0,0,0,,{\\fad(150,150)}REVATI KA VIVAH\\NBALRAM JI SE HUA!
Dialogue: 0,0:01:50.20,0:01:59.60,Default,,0,0,0,,{\\fad(150,400)}Gupt rahasyon ke liye FOLLOW karein\\N{\\c&H0033CFFF&}PAURANIK HARRY{\\c&H00FFFFFF&}
"""

def generate_audio():
    sr = 44100
    dur = 120.0
    n = int(sr * dur)
    random.seed(2026)
    samples = [0.0] * n

    for i in range(n):
        t = i / sr
        tension = min(1.0, t / 80.0)
        lfo = 0.5 + 0.5 * math.sin(2.0 * math.pi * 0.08 * t)
        drone = (
            0.22 * math.sin(2.0 * math.pi * 65.41 * t)
            + 0.16 * math.sin(2.0 * math.pi * 98.00 * t) * (0.65 + 0.35 * lfo)
            + 0.11 * math.sin(2.0 * math.pi * 130.81 * t) * lfo
            + 0.05 * math.sin(2.0 * math.pi * 196.00 * t)
        )
        shimmer = (0.015 + 0.032 * tension) * math.sin(2.0 * math.pi * (523.25 + 4.0 * math.sin(0.2 * t)) * t)
        noise = (random.random() * 2.0 - 1.0) * 0.014
        samples[i] = drone + shimmer + noise

    # Temple bell strikes at scene transitions
    for idx, tb in enumerate([0.2, 20.0, 40.0, 60.0, 80.0, 100.0]):
        s_idx = int(tb * sr)
        freq = 392.0 if idx % 2 == 0 else 523.25
        amp = 0.34 if idx in (0, 3) else 0.24
        for j in range(int(4.0 * sr)):
            if s_idx + j < n:
                dt = j / sr
                env = math.exp(-dt * 1.15)
                samples[s_idx + j] += amp * env * (
                    0.55 * math.sin(2.0 * math.pi * freq * dt)
                    + 0.30 * math.sin(2.0 * math.pi * freq * 2.01 * dt) * math.exp(-dt * 1.6)
                )

    # Subtle cosmic clock ticking during Brahmalok & Time Dilation (45s - 80s)
    for sec in range(45, 80):
        s_idx = int(sec * sr)
        for j in range(int(0.04 * sr)):
            if s_idx + j < n:
                dt = j / sr
                env = math.exp(-dt * 130.0)
                samples[s_idx + j] += 0.22 * env * math.sin(2.0 * math.pi * 1650.0 * dt)

    # Cosmic reveal sub-boom at 60s and 80s
    for tb in [60.0, 80.0]:
        bs = int(tb * sr)
        for j in range(int(2.8 * sr)):
            if bs + j < n:
                dt = j / sr
                env = math.exp(-dt * 1.45)
                f = 68.0 * math.exp(-dt * 0.8) + 29.0
                samples[bs + j] += 0.65 * env * math.sin(2.0 * math.pi * f * dt)

    fi, fo = int(0.4 * sr), int(1.6 * sr)
    for i in range(fi):
        samples[i] *= i / fi
    for i in range(fo):
        samples[n - 1 - i] *= i / fo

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
    print(f"Generated {BG_AUDIO} (120s)")

async def gen_voiceover():
    files = []
    for i, (t_start, text) in enumerate(LINES):
        out_mp3 = os.path.join(WORK_DIR, f"kvo_{i+1}.mp3")
        if os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 1024:
            print(f"Reusing {out_mp3}")
            files.append((t_start, out_mp3))
            continue
        for attempt in range(4):
            try:
                comm = edge_tts.Communicate(text, VOICE, rate="-10%", pitch="-6Hz")
                await comm.save(out_mp3)
                print(f"Generated {out_mp3}")
                break
            except Exception as e:
                print(f"Retry {attempt+1} for kvo_{i+1}: {e}")
                await asyncio.sleep(2.0)
        else:
            raise RuntimeError(f"Failed kvo_{i+1}")
        files.append((t_start, out_mp3))
        await asyncio.sleep(1.5)
    return files

def mix_audio(files):
    inputs = ["-i", BG_AUDIO]
    filter_parts = ["[0:a]volume=0.52[bg]"]
    mix_labels = ["[bg]"]
    for i, (t_start, path) in enumerate(files):
        inputs.extend(["-i", path])
        delay_ms = int(t_start * 1000)
        filter_parts.append(
            f"[{i+1}:a]adelay={delay_ms}|{delay_ms},volume=1.55,"
            f"aecho=0.8:0.85:60:0.15[v{i+1}]"
        )
        mix_labels.append(f"[v{i+1}]")
    filter_parts.append(
        f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:dropout_transition=0:normalize=0,"
        f"alimiter=limit=0.95[outa]"
    )
    subprocess.run([
        "ffmpeg", "-y", *inputs,
        "-filter_complex", ";".join(filter_parts),
        "-map", "[outa]", "-t", "120",
        "-c:a", "aac", "-b:a", "192k",
        MIXED_AUDIO
    ], check=True)
    print(f"Mixed audio saved: {MIXED_AUDIO}")

def render_video():
    with open(ASS_PATH, "w", encoding="utf-8") as f:
        f.write(ASS_CONTENT)

    clip_paths = []
    # 20s = 600 frames @ 30fps
    zoom_exprs = [
        "zoompan=z='min(zoom+0.00028,1.15)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1080x1920:fps=30",
        "zoompan=z='if(lte(zoom,1.0),1.15,max(1.0,zoom-0.00025))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.00030,1.17)':x='iw/2-(iw/zoom/2)':y='ih/3-(ih/zoom/3)':d=600:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.00032,1.18)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1080x1920:fps=30",
        "zoompan=z='if(lte(zoom,1.0),1.15,max(1.0,zoom-0.00025))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.00028,1.16)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=600:s=1080x1920:fps=30",
    ]
    for i, img in enumerate(IMAGES):
        clip = os.path.join(WORK_DIR, f"kclip_{i+1}.mp4")
        clip_paths.append(clip)
        vf = (
            f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
            f"{zoom_exprs[i]},"
            f"eq=contrast=1.06:brightness=-0.02:saturation=1.10,"
            f"vignette=PI/5,"
            f"fade=t=in:st=0:d=0.45,fade=t=out:st=19.55:d=0.45"
        )
        print(f"Rendering kclip {i+1}/6...")
        subprocess.run([
            "ffmpeg", "-y", "-loop", "1", "-i", img,
            "-vf", vf, "-t", "20",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "fast", "-crf", "22",
            clip
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    concat_list = os.path.join(WORK_DIR, "kclips.txt")
    with open(concat_list, "w") as f:
        for c in clip_paths:
            f.write(f"file '{c}'\n")

    print("Rendering final 2-minute Kakudmi & Revati 9:16 MP4...")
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
    img = Image.open(IMAGES[3]).convert("RGBA")  # cosmic vortex clocks & Earth
    iw, ih = img.size
    scale = max(tw / iw, th / ih)
    nw, nh = int(iw * scale), int(ih * scale)
    img = img.resize((nw, nh), Image.Resampling.LANCZOS)
    img = img.crop(((nw - tw) // 2, (nh - th) // 2, (nw + tw) // 2, (nh + th) // 2))
    img = ImageEnhance.Contrast(img).enhance(1.18)
    img = ImageEnhance.Color(img).enhance(1.22)

    ov = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    d_ov = ImageDraw.Draw(ov)
    for y in range(600):
        d_ov.line([(0, y), (tw, y)], fill=(6, 8, 18, int(220 * (1 - y / 600) ** 1.3)))
    for y in range(th - 560, th):
        p = (y - (th - 560)) / 560
        d_ov.line([(0, y), (tw, y)], fill=(6, 8, 18, int(235 * p ** 1.2)))
    img = Image.alpha_composite(img, ov)
    draw = ImageDraw.Draw(img)

    def d_text(text, y, font, fill, stroke_w=10):
        bb = draw.textbbox((0, 0), text, font=font, stroke_width=stroke_w)
        x = (tw - (bb[2] - bb[0])) // 2
        draw.text((x + 5, y + 7), text, font=font, fill=(0, 0, 0, 180))
        draw.text((x, y), text, font=font, fill=fill, stroke_width=stroke_w, stroke_fill=(0, 0, 0, 255))

    f_badge = ImageFont.truetype(FONT_BOLD, 38)
    bt = "PAURANIK HARRY  •  @pauranikharry"
    bb = draw.textbbox((0, 0), bt, font=f_badge)
    bw, bh = bb[2] - bb[0], bb[3] - bb[1]
    bx1, by1 = (tw - (bw + 72)) // 2, 82
    draw.rounded_rectangle([bx1, by1, bx1 + bw + 72, by1 + bh + 36], radius=40, fill=(18, 12, 6, 225), outline=(255, 205, 55, 255), width=4)
    draw.text((bx1 + 36, by1 + 14), bt, font=f_badge, fill=(255, 212, 70, 255))

    d_text("20 MINUTE =", 225, ImageFont.truetype(FONT_BOLD, 92), (255, 255, 255, 255), 10)
    d_text("27 MAHAYUG!", 340, ImageFont.truetype(FONT_BOLD, 98), (255, 210, 60, 255), 11)
    d_text("RAJA KAKUDMI", 1495, ImageFont.truetype(FONT_BOLD, 84), (255, 255, 255, 255), 10)
    d_text("TIME TRAVEL", 1595, ImageFont.truetype(FONT_BOLD, 94), (255, 210, 60, 255), 11)
    draw.rounded_rectangle([240, 1735, 840, 1743], radius=4, fill=(255, 205, 60, 255))
    d_text("PURANON KA GUPT RAHASYA", 1768, ImageFont.truetype(FONT_BOLD, 42), (255, 228, 145, 255), 5)
    draw.rectangle([18, 18, tw - 18, th - 18], outline=(255, 205, 60, 180), width=4)

    img.convert("RGB").save(THUMB_OUT, quality=94)
    print(f"Saved thumbnail: {THUMB_OUT}")

async def main():
    generate_audio()
    files = await gen_voiceover()
    mix_audio(files)
    render_video()
    make_thumbnail()

if __name__ == "__main__":
    asyncio.run(main())
