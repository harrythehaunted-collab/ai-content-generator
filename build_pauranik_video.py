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
    os.path.join(ARTIFACT_DIR, "pauranik_scene_1_1798458715457.jpg"),
    os.path.join(ARTIFACT_DIR, "pauranik_scene_2_1798458708162.jpg"),
    os.path.join(ARTIFACT_DIR, "pauranik_scene_3_1798458791396.jpg"),
    os.path.join(ARTIFACT_DIR, "pauranik_scene_4_1798458736041.jpg"),
    os.path.join(ARTIFACT_DIR, "pauranik_scene_5_1798458719355.jpg"),
    os.path.join(ARTIFACT_DIR, "pauranik_scene_6_1798458737229.jpg"),
]

BG_AUDIO = os.path.join(WORK_DIR, "pauranik_audio.wav")
MIXED_AUDIO = os.path.join(WORK_DIR, "pauranik_audio_with_vo.m4a")
ASS_PATH = os.path.join(WORK_DIR, "pauranik_subtitles.ass")
OUTPUT_VIDEO = os.path.join(WORK_DIR, "pauranik_kakbhushundi_9x16_60s.mp4")

VOICE = "hi-IN-MadhurNeural"

LINES = [
    (0.4,  "हमारे पुराणों में एक ऐसे अमर रहस्य का ज़िक्र है... जिसे बहुत कम लोग जानते हैं।"),
    (10.3, "उनका नाम है काकभुशुण्डि... एक ऐसा कौवा, जो समय के बंधन से आज़ाद है।"),
    (20.3, "कहा जाता है कि उन्होंने रामायण को ग्यारह बार... अपनी आँखों से होते देखा है।"),
    (30.3, "और महाभारत को सोलह बार... लेकिन हर बार, उस युद्ध का अंत अलग था।"),
    (40.3, "मतलब जिसे आज विज्ञान मल्टीवर्स कहता है... हमारे ऋषि हज़ारों साल पहले लिख चुके थे।"),
    (50.2, "काकभुशुण्डि आज भी काल के पार सब देख रहे हैं। ऐसे ही गुप्त रहस्यों के लिए फ़ॉलो करें।"),
]

ASS_CONTENT = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,66,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,1,0,1,6,4,2,80,80,340,1
Style: GoldHook,DejaVu Sans,74,&H0033CFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,2,0,1,7,5,2,70,70,350,1
Style: Tag,DejaVu Sans,42,&H0044CCFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,4,0,1,4,2,8,60,60,150,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,0:00:00.20,0:00:59.50,Tag,,0,0,0,,{\\fad(300,400)}✦ GUPT PAURANIK RAHASYA ✦
Dialogue: 0,0:00:00.30,0:00:05.00,GoldHook,,0,0,0,,{\\fad(150,150)}PURANON KA EK AISA\\NAMAR RAHASYA...
Dialogue: 0,0:00:05.00,0:00:09.80,Default,,0,0,0,,{\\fad(150,200)}...jise bahut kam log\\N{\\c&H0033CFFF&}jante hain.{\\c&H00FFFFFF&}
Dialogue: 0,0:00:10.30,0:00:15.20,GoldHook,,0,0,0,,{\\fad(200,150)}KAKBHUSHUNDI
Dialogue: 0,0:00:15.20,0:00:19.80,Default,,0,0,0,,{\\fad(150,200)}Ek aisa kauwa jo\\N{\\c&H0033CFFF&}samay se azaad hai.{\\c&H00FFFFFF&}
Dialogue: 0,0:00:20.30,0:00:25.20,Default,,0,0,0,,{\\fad(200,150)}Unhone RAMAYAN ko...
Dialogue: 0,0:00:25.20,0:00:29.80,GoldHook,,0,0,0,,{\\fad(150,200)}11 BAAR\\Napni aankhon se dekha!
Dialogue: 0,0:00:30.30,0:00:35.00,Default,,0,0,0,,{\\fad(200,150)}Aur {\\c&H0033CFFF&}MAHABHARAT{\\c&H00FFFFFF&}\\Nko 16 baar...
Dialogue: 0,0:00:35.00,0:00:39.80,Default,,0,0,0,,{\\fad(150,200)}...har baar yuddh ka ant\\N{\\c&H0033CFFF&}ALAG THA!{\\c&H00FFFFFF&}
Dialogue: 0,0:00:40.30,0:00:45.20,Default,,0,0,0,,{\\fad(200,150)}Jise aaj vigyan\\N{\\c&H0033CFFF&}MULTIVERSE{\\c&H00FFFFFF&} kehta hai...
Dialogue: 0,0:00:45.20,0:00:49.80,Default,,0,0,0,,{\\fad(150,200)}...hamare rishi hazaron\\Nsaal pehle likh chuke the.
Dialogue: 0,0:00:50.20,0:00:55.50,GoldHook,,0,0,0,,{\\fad(100,150)}WOH AAJ BHI\\NKAAL KE PAAR DEKH RAHE HAIN.
Dialogue: 0,0:00:55.50,0:00:59.80,Default,,0,0,0,,{\\fad(150,400)}Aise hi gupt rahasyon ke\\Nliye {\\c&H0033CFFF&}FOLLOW{\\c&H00FFFFFF&} karein.
"""

def generate_mystical_audio():
    sr = 44100
    dur = 60.0
    n = int(sr * dur)
    random.seed(108)
    samples = [0.0] * n

    # 1. Deep resonant Tanpura / Om drone (Sa=65.4Hz C2, Pa=98Hz G2, upper Sa=130.8Hz)
    for i in range(n):
        t = i / sr
        tension = min(1.0, t / 50.0)
        lfo = 0.5 + 0.5 * math.sin(2.0 * math.pi * 0.11 * t)
        drone = (
            0.24 * math.sin(2.0 * math.pi * 65.41 * t)
            + 0.16 * math.sin(2.0 * math.pi * 98.00 * t) * (0.7 + 0.3 * lfo)
            + 0.12 * math.sin(2.0 * math.pi * 130.81 * t) * lfo
            + 0.05 * math.sin(2.0 * math.pi * 196.00 * t)
        )
        # Celestial shimmer
        shimmer = (0.015 + 0.03 * tension) * math.sin(2.0 * math.pi * (523.25 + 3.0 * math.sin(0.2 * t)) * t)
        noise = (random.random() * 2.0 - 1.0) * 0.015
        samples[i] = drone + shimmer + noise

    # 2. Temple bell strikes at scene transitions (0.2s, 10s, 20s, 30s, 40s, 50s)
    def add_bell(t_sec, base_freq, amp):
        s_idx = int(t_sec * sr)
        for j in range(int(4.0 * sr)):
            if s_idx + j < n:
                dt = j / sr
                env = math.exp(-dt * 1.15)
                val = (
                    0.55 * math.sin(2.0 * math.pi * base_freq * dt)
                    + 0.30 * math.sin(2.0 * math.pi * base_freq * 2.01 * dt) * math.exp(-dt * 1.6)
                    + 0.15 * math.sin(2.0 * math.pi * base_freq * 3.02 * dt) * math.exp(-dt * 2.4)
                )
                samples[s_idx + j] += amp * env * val

    for idx, t_bell in enumerate([0.2, 10.0, 20.0, 30.0, 40.0, 50.0]):
        freq = 392.0 if idx % 2 == 0 else 523.25
        add_bell(t_bell, freq, 0.38 if idx == 0 else 0.28)

    # 3. Subtle deep drum pulse building tension (from 12s to 55s)
    beat_t = 12.0
    while beat_t < 55.0:
        s_idx = int(beat_t * sr)
        amp = 0.22 if beat_t < 30.0 else (0.34 if beat_t < 45.0 else 0.45)
        for j in range(int(0.28 * sr)):
            if s_idx + j < n:
                dt = j / sr
                env = math.exp(-dt * 11.0)
                f = 82.0 * math.exp(-dt * 3.5) + 38.0
                samples[s_idx + j] += amp * env * math.sin(2.0 * math.pi * f * dt)
        beat_t += 1.5 if beat_t < 30.0 else (1.0 if beat_t < 45.0 else 0.75)

    # 4. Celestial sub-boom at 50s climax
    boom_s = int(50.0 * sr)
    for j in range(int(2.8 * sr)):
        if boom_s + j < n:
            dt = j / sr
            env = math.exp(-dt * 1.5)
            f = 68.0 * math.exp(-dt * 0.8) + 30.0
            samples[boom_s + j] += 0.62 * env * math.sin(2.0 * math.pi * f * dt)

    fade_in = int(0.4 * sr)
    fade_out = int(1.5 * sr)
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
            val = int(max(-1.0, min(1.0, s * scale)) * 32767)
            frames.extend(struct.pack("<h", val))
        wf.writeframes(frames)
    print(f"Generated {BG_AUDIO}")

async def gen_voiceover():
    files = []
    for i, (t_start, text) in enumerate(LINES):
        out_mp3 = os.path.join(WORK_DIR, f"pvo_{i+1}.mp3")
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
                print(f"Retry {attempt+1} for pvo_{i+1}: {e}")
                await asyncio.sleep(2.0)
        else:
            raise RuntimeError(f"Failed to generate pvo_{i+1}")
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
    n_mix = len(mix_labels)
    filter_parts.append(
        f"{''.join(mix_labels)}amix=inputs={n_mix}:duration=first:dropout_transition=0:normalize=0,"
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
        "zoompan=z='min(zoom+0.0005,1.15)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1080x1920:fps=30",
        "zoompan=z='if(lte(zoom,1.0),1.14,max(1.0,zoom-0.00045))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.0006,1.18)':x='iw/2-(iw/zoom/2)':y='ih/3-(ih/zoom/3)':d=300:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.0005,1.16)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1080x1920:fps=30",
        "zoompan=z='if(lte(zoom,1.0),1.16,max(1.0,zoom-0.0005))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.0006,1.18)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1080x1920:fps=30",
    ]
    for i, img in enumerate(IMAGES):
        clip = os.path.join(WORK_DIR, f"pclip_{i+1}.mp4")
        clip_paths.append(clip)
        vf = (
            f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
            f"{zoom_exprs[i]},"
            f"eq=contrast=1.06:brightness=-0.02:saturation=1.08,"
            f"vignette=PI/5,"
            f"fade=t=in:st=0:d=0.35,fade=t=out:st=9.65:d=0.35"
        )
        print(f"Rendering pclip {i+1}/6...")
        subprocess.run([
            "ffmpeg", "-y", "-loop", "1", "-i", img,
            "-vf", vf, "-t", "10",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "fast", "-crf", "22",
            clip
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    concat_list = os.path.join(WORK_DIR, "pclips.txt")
    with open(concat_list, "w") as f:
        for c in clip_paths:
            f.write(f"file '{c}'\n")

    print("Rendering final Pauranik 60s 9:16 MP4...")
    subprocess.run([
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", concat_list,
        "-i", MIXED_AUDIO,
        "-vf", f"ass={ASS_PATH}",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "medium", "-crf", "20",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest", "-movflags", "+faststart",
        OUTPUT_VIDEO
    ], check=True)
    print(f"DONE! Saved: {OUTPUT_VIDEO}")

async def main():
    generate_mystical_audio()
    files = await gen_voiceover()
    mix_audio(files)
    render_video()

if __name__ == "__main__":
    asyncio.run(main())
