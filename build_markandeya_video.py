import asyncio
import math
import os
import random
import struct
import subprocess
import wave
import edge_tts

ARTIFACT_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/bad9ecfd-bf1e-46c4-836a-efcbd109f722"
WORK_DIR = "/home/antigravity/harrythehaunted-collab/ai-content-generator"

IMAGES = [
    os.path.join(ARTIFACT_DIR, "mark_scene_1_1798462924689.jpg"),
    os.path.join(ARTIFACT_DIR, "mark_scene_2_1798462975921.jpg"),
    os.path.join(ARTIFACT_DIR, "pauranik_scene_1_1798458715457.jpg"),
    os.path.join(ARTIFACT_DIR, "pauranik_scene_3_1798458791396.jpg"),
    os.path.join(ARTIFACT_DIR, "pauranik_scene_4_1798458736041.jpg"),
    os.path.join(ARTIFACT_DIR, "pauranik_scene_5_1798458719355.jpg"),
    os.path.join(ARTIFACT_DIR, "pauranik_scene_2_1798458708162.jpg"),
    os.path.join(ARTIFACT_DIR, "pauranik_scene_6_1798458737229.jpg"),
]

BG_AUDIO = os.path.join(WORK_DIR, "markandeya_audio.wav")
MIXED_AUDIO = os.path.join(WORK_DIR, "markandeya_audio_with_vo.m4a")
ASS_PATH = os.path.join(WORK_DIR, "markandeya_subtitles.ass")
OUTPUT_VIDEO = os.path.join(WORK_DIR, "markandeya_rishi_amar_9x16_2min.mp4")

VOICE = "hi-IN-MadhurNeural"

# 8 scenes x 15 seconds = 120 seconds exact
LINES = [
    (0.6,   "कैसे एक सोलह साल के बालक ने... साक्षात् मृत्यु के देवता यमराज को हरा दिया? आइए जानते हैं मार्कंडेय ऋषि के अमर होने की गुप्त कथा।"),
    (15.5,  "ऋषि मृकंडु और उनकी पत्नी मरुद्मती ने... संतान प्राप्ति के लिए भगवान शिव की घोर तपस्या की। प्रसन्न होकर महादेव ने उन्हें दो विकल्प दिए।"),
    (30.5,  "पहला... एक गुणहीन पुत्र जो सौ वर्ष जिए। और दूसरा... एक अत्यंत ज्ञानी और तेजस्वी पुत्र, जिसकी आयु केवल सोलह वर्ष होगी। उन्होंने दूसरा विकल्प चुना।"),
    (45.5,  "जब बालक मार्कंडेय को अपनी सोलह वर्ष की अल्प आयु का सत्य पता चला... तो वह डरा नहीं। उसने महामृत्युंजय मंत्र की रचना कर... शिव की आराधना शुरू कर दी।"),
    (60.5,  "अंततः वह अंतिम दिन आ पहुँचा। काल के देवता यमराज अपने भैंसे पर सवार होकर... मार्कंडेय के प्राण लेने आ गए।"),
    (75.5,  "मार्कंडेय ने तुरंत शिवलिंग को अपनी बाहों में कसकर थाम लिया। जैसे ही यमराज का काल-पाश आगे बढ़ा... साक्षात् महादेव शिवलिंग से प्रकट हो गए।"),
    (90.5,  "भगवान शिव के क्रोध और त्रिशूल के आगे... मृत्यु के देवता यमराज भी नतमस्तक हो गए। और काल को वहाँ से खाली हाथ लौटना पड़ा।"),
    (105.5, "तब प्रसन्न होकर महादेव ने मार्कंडेय को वरदान दिया... कि तुम सदा के लिए अमर रहोगे। और हर प्रलय के बाद भी जीवित रहोगे। हर हर महादेव।"),
]

ASS_CONTENT = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,64,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,1,0,1,6,4,2,80,80,330,1
Style: GoldHook,DejaVu Sans,72,&H0033CFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,2,0,1,7,5,2,70,70,340,1
Style: Tag,DejaVu Sans,40,&H0044CCFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,4,0,1,4,2,8,60,60,145,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,0:00:00.20,0:01:59.50,Tag,,0,0,0,,{\\fad(300,400)}✦ MARKANDEYA RISHI • AMAR RAHASYA ✦
Dialogue: 0,0:00:00.50,0:00:07.80,GoldHook,,0,0,0,,{\\fad(150,150)}KAISE EK 16 SAAL KE\\NBALAK NE YAMRAJ KO HARAYA?
Dialogue: 0,0:00:07.80,0:00:14.70,Default,,0,0,0,,{\\fad(150,200)}Markandeya Rishi ke\\N{\\c&H0033CFFF&}amar hone ki gupt katha.{\\c&H00FFFFFF&}
Dialogue: 0,0:00:15.40,0:00:22.80,Default,,0,0,0,,{\\fad(200,150)}Rishi Mrikandu ne\\NBhagwan Shiv ki ghor tapasya ki.
Dialogue: 0,0:00:22.80,0:00:29.70,Default,,0,0,0,,{\\fad(150,200)}Mahadev ne unhe\\N{\\c&H0033CFFF&}do vikalp diye.{\\c&H00FFFFFF&}
Dialogue: 0,0:00:30.40,0:00:38.20,Default,,0,0,0,,{\\fad(200,150)}Ek gunheen putra (100 varsh)\\Nya ek {\\c&H0033CFFF&}gyani putra (16 varsh).{\\c&H00FFFFFF&}
Dialogue: 0,0:00:38.20,0:00:44.70,GoldHook,,0,0,0,,{\\fad(150,200)}Unhone 16 VARSH wala\\Nvikalp chuna!
Dialogue: 0,0:00:45.40,0:00:52.80,Default,,0,0,0,,{\\fad(200,150)}Markandeya dara nahi...
Dialogue: 0,0:00:52.80,0:00:59.70,GoldHook,,0,0,0,,{\\fad(150,200)}MAHAMRITYUNJAYA MANTRA\\Nse Shiv ko pukaara.
Dialogue: 0,0:01:00.40,0:01:07.80,Default,,0,0,0,,{\\fad(200,150)}Antatah woh antim din\\Naa pahuncha...
Dialogue: 0,0:01:07.80,0:01:14.70,GoldHook,,0,0,0,,{\\fad(150,200)}YAMRAJ PRAN LENE\\NAA GAYE!
Dialogue: 0,0:01:15.40,0:01:22.80,Default,,0,0,0,,{\\fad(200,150)}Markandeya ne Shivling ko\\Nkas kar thaam liya...
Dialogue: 0,0:01:22.80,0:01:29.70,GoldHook,,0,0,0,,{\\fad(100,200)}SHIVLING SE\\NMAHADEV PRAGAT HO GAYE!
Dialogue: 0,0:01:30.40,0:01:37.80,Default,,0,0,0,,{\\fad(200,150)}Shiv ke trishul ke aage\\NYamraj natmastak ho gaye...
Dialogue: 0,0:01:37.80,0:01:44.70,Default,,0,0,0,,{\\fad(150,200)}...aur kaal ko {\\c&H0033CFFF&}khali haath\\Nlautna pada.{\\c&H00FFFFFF&}
Dialogue: 0,0:01:45.40,0:01:53.00,GoldHook,,0,0,0,,{\\fad(150,150)}TUM SADA KE LIYE\\NAMAR RAHOGE!
Dialogue: 0,0:01:53.00,0:01:59.60,Default,,0,0,0,,{\\fad(150,400)}Comment karein:\\N{\\c&H0033CFFF&}HAR HAR MAHADEV!{\\c&H00FFFFFF&}
"""

def generate_audio():
    sr = 44100
    dur = 120.0
    n = int(sr * dur)
    random.seed(108)
    samples = [0.0] * n

    for i in range(n):
        t = i / sr
        tension = min(1.0, t / 85.0)
        lfo = 0.5 + 0.5 * math.sin(2.0 * math.pi * 0.09 * t)
        drone = (
            0.22 * math.sin(2.0 * math.pi * 65.41 * t)
            + 0.16 * math.sin(2.0 * math.pi * 98.00 * t) * (0.65 + 0.35 * lfo)
            + 0.11 * math.sin(2.0 * math.pi * 130.81 * t) * lfo
            + 0.05 * math.sin(2.0 * math.pi * 196.00 * t)
        )
        shimmer = (0.012 + 0.03 * tension) * math.sin(2.0 * math.pi * (523.25 + 3.0 * math.sin(0.18 * t)) * t)
        noise = (random.random() * 2.0 - 1.0) * 0.014
        samples[i] = drone + shimmer + noise

    def add_bell(t_sec, base_freq, amp):
        s_idx = int(t_sec * sr)
        for j in range(int(4.2 * sr)):
            if s_idx + j < n:
                dt = j / sr
                env = math.exp(-dt * 1.1)
                val = (
                    0.55 * math.sin(2.0 * math.pi * base_freq * dt)
                    + 0.30 * math.sin(2.0 * math.pi * base_freq * 2.01 * dt) * math.exp(-dt * 1.6)
                    + 0.15 * math.sin(2.0 * math.pi * base_freq * 3.02 * dt) * math.exp(-dt * 2.4)
                )
                samples[s_idx + j] += amp * env * val

    for idx, tb in enumerate([0.2, 15.0, 30.0, 45.0, 60.0, 75.0, 90.0, 105.0]):
        add_bell(tb, 392.0 if idx % 2 == 0 else 523.25, 0.35 if idx in (0, 5) else 0.24)

    # Accelerating deep drum pulse from 45s to 105s
    bt = 45.0
    while bt < 105.0:
        s_idx = int(bt * sr)
        amp = 0.26 if bt < 60.0 else (0.38 if bt < 75.0 else 0.44)
        for j in range(int(0.28 * sr)):
            if s_idx + j < n:
                dt = j / sr
                env = math.exp(-dt * 10.5)
                f = 84.0 * math.exp(-dt * 3.5) + 38.0
                samples[s_idx + j] += amp * env * math.sin(2.0 * math.pi * f * dt)
        bt += 1.25 if bt < 60.0 else (0.85 if bt < 75.0 else 0.72)

    # Massive divine sub-boom when Shiva manifests at 75.0s
    boom_s = int(75.0 * sr)
    for j in range(int(3.2 * sr)):
        if boom_s + j < n:
            dt = j / sr
            env = math.exp(-dt * 1.3)
            f = 70.0 * math.exp(-dt * 0.75) + 28.0
            samples[boom_s + j] += 0.72 * env * math.sin(2.0 * math.pi * f * dt)

    fade_in = int(0.4 * sr)
    fade_out = int(1.8 * sr)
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
    print(f"Generated {BG_AUDIO} (120s)")

async def gen_voiceover():
    files = []
    for i, (t_start, text) in enumerate(LINES):
        out_mp3 = os.path.join(WORK_DIR, f"mvo_{i+1}.mp3")
        if os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 1024:
            print(f"Reusing {out_mp3}")
            files.append((t_start, out_mp3))
            continue
        for attempt in range(4):
            try:
                comm = edge_tts.Communicate(text, VOICE, rate="-12%", pitch="-6Hz")
                await comm.save(out_mp3)
                print(f"Generated {out_mp3}")
                break
            except Exception as e:
                print(f"Retry {attempt+1} for mvo_{i+1}: {e}")
                await asyncio.sleep(2.0)
        else:
            raise RuntimeError(f"Failed mvo_{i+1}")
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
            f"aecho=0.8:0.85:65:0.16[v{i+1}]"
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
    # 15 seconds = 450 frames @ 30fps per clip
    zoom_exprs = [
        "zoompan=z='min(zoom+0.00035,1.15)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=450:s=1080x1920:fps=30",
        "zoompan=z='if(lte(zoom,1.0),1.14,max(1.0,zoom-0.00032))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=450:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.00038,1.17)':x='iw/2-(iw/zoom/2)':y='ih/3-(ih/zoom/3)':d=450:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.00036,1.16)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=450:s=1080x1920:fps=30",
        "zoompan=z='if(lte(zoom,1.0),1.16,max(1.0,zoom-0.00035))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=450:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.00042,1.19)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=450:s=1080x1920:fps=30",
        "zoompan=z='if(lte(zoom,1.0),1.15,max(1.0,zoom-0.00032))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=450:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.00036,1.16)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=450:s=1080x1920:fps=30",
    ]
    for i, img in enumerate(IMAGES):
        clip = os.path.join(WORK_DIR, f"mclip_{i+1}.mp4")
        clip_paths.append(clip)
        vf = (
            f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
            f"{zoom_exprs[i]},"
            f"eq=contrast=1.06:brightness=-0.02:saturation=1.08,"
            f"vignette=PI/5,"
            f"fade=t=in:st=0:d=0.4,fade=t=out:st=14.6:d=0.4"
        )
        print(f"Rendering mclip {i+1}/8...")
        subprocess.run([
            "ffmpeg", "-y", "-loop", "1", "-i", img,
            "-vf", vf, "-t", "15",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "fast", "-crf", "22",
            clip
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    concat_list = os.path.join(WORK_DIR, "mclips.txt")
    with open(concat_list, "w") as f:
        for c in clip_paths:
            f.write(f"file '{c}'\n")

    print("Rendering final 2-minute (120s) 9:16 Markandeya MP4...")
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

async def main():
    generate_audio()
    files = await gen_voiceover()
    mix_audio(files)
    render_video()

if __name__ == "__main__":
    asyncio.run(main())
