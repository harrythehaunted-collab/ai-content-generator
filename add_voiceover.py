import asyncio
import os
import subprocess
import edge_tts

WORK_DIR = "/home/antigravity/harrythehaunted-collab/ai-content-generator"
VOICE = "hi-IN-MadhurNeural"

# (start_time_sec, text)
LINES = [
    (0.4,  "अगर रात तीन बजे... तुम्हें अपना ही नंबर कॉल करे... तो मत उठाना।"),
    (10.4, "मुझे लगा कोई प्रैंक है... और मैंने कॉल उठा लिया।"),
    (20.4, "दूसरी तरफ से सिर्फ भारी साँसें आ रही थीं... और मेरे ही कमरे की घड़ी की टिक-टिक।"),
    (30.4, "फिर उसने धीरे से कहा... पीछे मत मुड़ना।"),
    (40.4, "मैंने काँपते हुए शीशे में देखा... दरवाज़ा अंदर से बंद था।"),
    (50.3, "कॉल मत काटना... मैं तुम्हारे बेड के नीचे हूँ। फ़ॉलो करो, अगर रात में अकेले हो।"),
]

async def gen_lines():
    files = []
    for i, (t_start, text) in enumerate(LINES):
        out_mp3 = os.path.join(WORK_DIR, f"vo_{i+1}.mp3")
        if os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 1024:
            print(f"Reusing voiceover line {i+1}: {out_mp3}")
            files.append((t_start, out_mp3))
            continue
        for attempt in range(3):
            try:
                comm = edge_tts.Communicate(text, VOICE, rate="-12%", pitch="-8Hz")
                await comm.save(out_mp3)
                print(f"Generated voiceover line {i+1}: {out_mp3}")
                break
            except Exception as e:
                print(f"Retry {attempt+1} for line {i+1} after error: {e}")
                await asyncio.sleep(2.0)
        else:
            raise RuntimeError(f"Failed to generate line {i+1}")
        files.append((t_start, out_mp3))
        await asyncio.sleep(1.5)
    return files

def mix_and_render(files):
    # Mix voiceover lines at exact timestamps with ffmpeg adelay + amix over ducked horror_audio.wav
    bg_audio = os.path.join(WORK_DIR, "horror_audio.wav")
    final_audio = os.path.join(WORK_DIR, "horror_audio_with_vo.m4a")
    src_video = os.path.join(WORK_DIR, "horror_video_9x16_60s.mp4")
    out_video = os.path.join(WORK_DIR, "horror_video_9x16_60s_voiceover.mp4")

    inputs = ["-i", bg_audio]
    filter_parts = []
    mix_labels = ["[bg]"]

    # Keep horror bg strong and atmospheric, slightly lowered so deep VO cuts through
    filter_parts.append("[0:a]volume=0.58[bg]")

    for i, (t_start, path) in enumerate(files):
        inputs.extend(["-i", path])
        delay_ms = int(t_start * 1000)
        # Subtle echo/reverb + bass boost for creepy horror narrator feel
        filter_parts.append(
            f"[{i+1}:a]adelay={delay_ms}|{delay_ms},volume=1.55,"
            f"aecho=0.8:0.85:60:0.18[v{i+1}]"
        )
        mix_labels.append(f"[v{i+1}]")

    n_mix = len(mix_labels)
    filter_parts.append(
        f"{''.join(mix_labels)}amix=inputs={n_mix}:duration=first:dropout_transition=0:normalize=0,"
        f"alimiter=limit=0.95[outa]"
    )

    filter_complex = ";".join(filter_parts)
    cmd_audio = [
        "ffmpeg", "-y",
        *inputs,
        "-filter_complex", filter_complex,
        "-map", "[outa]",
        "-t", "60",
        "-c:a", "aac", "-b:a", "192k",
        final_audio
    ]
    print("Mixing horror background + deep Hindi voiceover...")
    subprocess.run(cmd_audio, check=True)

    # Mux new audio onto existing 1080x1920 video without re-encoding video stream (super fast!)
    cmd_mux = [
        "ffmpeg", "-y",
        "-i", src_video,
        "-i", final_audio,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "copy",
        "-c:a", "copy",
        "-shortest",
        "-movflags", "+faststart",
        out_video
    ]
    print("Muxing voiceover into final 1080x1920 MP4...")
    subprocess.run(cmd_mux, check=True)
    print(f"DONE! Saved: {out_video}")

async def main():
    files = await gen_lines()
    mix_and_render(files)

if __name__ == "__main__":
    asyncio.run(main())
