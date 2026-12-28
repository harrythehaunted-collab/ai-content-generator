import asyncio
import math
import os
import random
import struct
import subprocess
import wave
import edge_tts

WORK_DIR = "/home/antigravity/harrythehaunted-collab/ai-content-generator"
BG_AUDIO = os.path.join(WORK_DIR, "hw_audio.wav")
MIXED_AUDIO = os.path.join(WORK_DIR, "hw_audio_with_vo.m4a")
ASS_PATH = os.path.join(WORK_DIR, "hw_subtitles.ass")
RAW_VFX = os.path.join(WORK_DIR, "hw_vfx_bg.mp4")
OUTPUT_VIDEO = os.path.join(WORK_DIR, "hardwork_harry_ai_rules_9x16_60s.mp4")

VOICE = "hi-IN-MadhurNeural"

# 60s worldwide trending Hindi motivation script (AI Era & 3 Rules)
LINES = [
    (0.3,  "दो हज़ार छब्बीस में... दुनिया बदल चुकी है। ए आई के इस ज़माने में... निन्यानवे प्रतिशत लोग पीछे रह जाएंगे।"),
    (10.5, "क्योंकि वो आज भी पुराने तरीके से मेहनत कर रहे हैं... जबकि स्मार्ट लोग सिस्टम बना रहे हैं।"),
    (20.5, "रूल नंबर एक... सिर्फ़ कड़ी मेहनत नहीं, सही दिशा में काम करो। हर रोज़ एक नई स्किल सीखो।"),
    (30.5, "रूल नंबर दो... शोर मत मचाओ। चुपचाप अपनी काबिलियत बनाओ... ताकि तुम्हारी सफलता खुद बोले।"),
    (40.5, "रूल नंबर तीन... कंसिस्टेंसी। जब सब थक कर रुक जाते हैं... असली विजेता वहीं से शुरू करता है।"),
    (50.3, "आज फैसला तुम्हारा है... भीड़ का हिस्सा बनना है या इतिहास बनाना है। हार्डवर्क हैरी को अभी फ़ॉलो करो।"),
]

ASS_CONTENT = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,68,&H00FFFFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,1,0,1,7,4,2,80,80,780,1
Style: GoldHook,DejaVu Sans,82,&H0022CCFF,&H000000FF,&H00000000,&HA0000000,-1,0,0,0,100,100,2,0,1,8,5,2,65,65,780,1
Style: Brand,DejaVu Sans,42,&H0022CCFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,4,0,1,4,2,8,60,60,150,1
Style: RuleTag,DejaVu Sans,54,&H00FFFFFF,&H000000FF,&H000088FF,&H90000000,-1,0,0,0,100,100,3,0,1,5,3,8,60,60,260,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 2,0:00:00.20,0:00:59.60,Brand,,0,0,0,,{\\fad(250,300)}⚡ HARDWORK HARRY  •  @hardwork_harry ⚡
Dialogue: 1,0:00:00.30,0:00:09.80,RuleTag,,0,0,0,,{\\fad(150,150)}TRENDING • 2026
Dialogue: 0,0:00:00.30,0:00:05.00,GoldHook,,0,0,0,,{\\fad(120,120)}2026 MEIN DUNIYA\\NBADAL CHUKI HAI!
Dialogue: 0,0:00:05.00,0:00:09.80,Default,,0,0,0,,{\\fad(120,150)}AI ke is zamane mein\\N{\\c&H003344FF&}99% LOG{\\c&H00FFFFFF&} peechhe reh jayenge.
Dialogue: 0,0:00:10.40,0:00:15.20,Default,,0,0,0,,{\\fad(150,120)}Woh aaj bhi purane\\Ntariqe se mehnat kar rahe hain...
Dialogue: 0,0:00:15.20,0:00:19.80,GoldHook,,0,0,0,,{\\fad(120,150)}SMART LOG\\NSYSTEM BANATE HAIN!
Dialogue: 1,0:00:20.30,0:00:29.80,RuleTag,,0,0,0,,{\\fad(150,150)}RULE #1
Dialogue: 0,0:00:20.40,0:00:25.20,GoldHook,,0,0,0,,{\\fad(120,120)}SAHI DISHA MEIN\\NKAAM KARO!
Dialogue: 0,0:00:25.20,0:00:29.80,Default,,0,0,0,,{\\fad(120,150)}Har roz ek\\N{\\c&H0022CCFF&}NAYI SKILL{\\c&H00FFFFFF&} seekho.
Dialogue: 1,0:00:30.30,0:00:39.80,RuleTag,,0,0,0,,{\\fad(150,150)}RULE #2
Dialogue: 0,0:00:30.40,0:00:35.20,GoldHook,,0,0,0,,{\\fad(120,120)}SHOR MAT MACHAO!
Dialogue: 0,0:00:35.20,0:00:39.80,Default,,0,0,0,,{\\fad(120,150)}Chupchaap kaabiliyat banao...\\Nsafalta {\\c&H0022CCFF&}KHUD BOLEGI.{\\c&H00FFFFFF&}
Dialogue: 1,0:00:40.30,0:00:49.80,RuleTag,,0,0,0,,{\\fad(150,150)}RULE #3
Dialogue: 0,0:00:40.40,0:00:45.20,GoldHook,,0,0,0,,{\\fad(120,120)}CONSISTENCY!
Dialogue: 0,0:00:45.20,0:00:49.80,Default,,0,0,0,,{\\fad(120,150)}Asli vijeta wahin se\\N{\\c&H0022CCFF&}SHURU KARTA HAI.{\\c&H00FFFFFF&}
Dialogue: 1,0:00:50.20,0:00:59.60,RuleTag,,0,0,0,,{\\fad(150,200)}YOUR CHOICE
Dialogue: 0,0:00:50.30,0:00:55.30,GoldHook,,0,0,0,,{\\fad(120,120)}BHEED BANNA HAI\\NYA ITIHAAS?
Dialogue: 0,0:00:55.30,0:00:59.60,Default,,0,0,0,,{\\fad(120,300)}{\\c&H0022CCFF&}HARDWORK HARRY{\\c&H00FFFFFF&}\\Nko abhi FOLLOW karo!
"""

def generate_motivational_audio():
    sr = 44100
    dur = 60.0
    n = int(sr * dur)
    random.seed(2026)
    samples = [0.0] * n

    for i in range(n):
        t = i / sr
        energy = 0.4 + 0.6 * min(1.0, t / 50.0)
        # Epic driving synth bass chord progression (Am - F - C - G)
        bar = int(t / 2.5) % 4
        freqs = [55.0, 43.65, 65.41, 49.0][bar]
        pad = (
            0.22 * math.sin(2.0 * math.pi * freqs * t)
            + 0.14 * math.sin(2.0 * math.pi * freqs * 2.0 * t)
            + 0.08 * math.sin(2.0 * math.pi * freqs * 3.0 * t)
        )
        pulse = 0.5 + 0.5 * math.sin(2.0 * math.pi * 2.0 * t)
        samples[i] = energy * pad * (0.65 + 0.35 * pulse)

    # Punchy cinematic kick hits every 0.5s (120 BPM motivational drive)
    for k in range(120):
        s_idx = int(k * 0.5 * sr)
        amp = 0.30 if k < 40 else (0.42 if k < 80 else 0.50)
        if k % 20 == 0:
            amp += 0.25  # big impact on rule transitions
        for j in range(int(0.18 * sr)):
            if s_idx + j < n:
                dt = j / sr
                env = math.exp(-dt * 18.0)
                f = 110.0 * math.exp(-dt * 14.0) + 42.0
                samples[s_idx + j] += amp * env * math.sin(2.0 * math.pi * f * dt)

    fade_in = int(0.3 * sr)
    fade_out = int(1.2 * sr)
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
        out_mp3 = os.path.join(WORK_DIR, f"hvo_{i+1}.mp3")
        if os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 1024:
            print(f"Reusing {out_mp3}")
            files.append((t_start, out_mp3))
            continue
        for attempt in range(4):
            try:
                comm = edge_tts.Communicate(text, VOICE, rate="-6%", pitch="-4Hz")
                await comm.save(out_mp3)
                print(f"Generated {out_mp3}")
                break
            except Exception as e:
                print(f"Retry {attempt+1} for hvo_{i+1}: {e}")
                await asyncio.sleep(2.0)
        else:
            raise RuntimeError(f"Failed hvo_{i+1}")
        files.append((t_start, out_mp3))
        await asyncio.sleep(1.5)
    return files

def mix_audio(files):
    inputs = ["-i", BG_AUDIO]
    filter_parts = ["[0:a]volume=0.48[bg]"]
    mix_labels = ["[bg]"]
    for i, (t_start, path) in enumerate(files):
        inputs.extend(["-i", path])
        delay_ms = int(t_start * 1000)
        filter_parts.append(
            f"[{i+1}:a]adelay={delay_ms}|{delay_ms},volume=1.60,"
            f"aecho=0.7:0.8:40:0.10[v{i+1}]"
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

def render_vfx_background():
    from PIL import Image, ImageDraw
    bg_png = os.path.join(WORK_DIR, "hw_bg.png")
    tw, th = 1080, 1920
    img = Image.new("RGB", (tw, th), (8, 10, 22))
    draw = ImageDraw.Draw(img)
    cx, cy = tw // 2, th // 2
    for r in range(900, 0, -6):
        p = 1.0 - r / 900.0
        red = int(8 + 38 * (p ** 2.2))
        grn = int(10 + 26 * (p ** 2.0))
        blu = int(22 + 54 * (p ** 1.6))
        draw.ellipse([cx - r, cy - r * 1.35, cx + r, cy + r * 1.35], fill=(red, grn, blu))
    img.save(bg_png)

    # Fast animated VFX: subtle hue wave + moving grid + zoom pulse + vignette + grain
    vf = (
        "scale=1080:1920,"
        "hue=h='12*sin(2*PI*t/10)':s='1.15+0.15*sin(2*PI*t/4)',"
        "drawgrid=w=120:h=120:t=1:c=0xFFCC33@0.11,"
        "noise=alls=7:allf=t,"
        "vignette=PI/4.2"
    )
    cmd = [
        "ffmpeg", "-y",
        "-loop", "1", "-i", bg_png,
        "-vf", vf, "-t", "60", "-r", "30",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "veryfast", "-crf", "22",
        RAW_VFX
    ]
    print("Rendering fast 60s VFX motion background...")
    subprocess.run(cmd, check=True)

def render_final():
    with open(ASS_PATH, "w", encoding="utf-8") as f:
        f.write(ASS_CONTENT)

    cmd = [
        "ffmpeg", "-y",
        "-i", RAW_VFX,
        "-i", MIXED_AUDIO,
        "-vf", f"ass={ASS_PATH}",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "fast", "-crf", "21",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest", "-movflags", "+faststart",
        OUTPUT_VIDEO
    ]
    print("Rendering final Hardwork Harry 60s 9:16 VFX MP4...")
    subprocess.run(cmd, check=True)
    print(f"DONE! Saved: {OUTPUT_VIDEO}")

async def main():
    if not os.path.exists(MIXED_AUDIO) or os.path.getsize(MIXED_AUDIO) < 10000:
        generate_motivational_audio()
        files = await gen_voiceover()
        mix_audio(files)
    else:
        print(f"Reusing existing mixed audio: {MIXED_AUDIO}")
    render_vfx_background()
    render_final()

if __name__ == "__main__":
    asyncio.run(main())
