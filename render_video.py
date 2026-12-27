import subprocess
import os

ARTIFACT_DIR = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/bad9ecfd-bf1e-46c4-836a-efcbd109f722"
WORK_DIR = "/home/antigravity/harrythehaunted-collab/ai-content-generator"

IMAGES = [
    os.path.join(ARTIFACT_DIR, "horror_scene_1_1798390271473.jpg"),
    os.path.join(ARTIFACT_DIR, "horror_scene_2_1798390266734.jpg"),
    os.path.join(ARTIFACT_DIR, "horror_scene_3_1798390266378.jpg"),
    os.path.join(ARTIFACT_DIR, "horror_scene_4_1798390269519.jpg"),
    os.path.join(ARTIFACT_DIR, "horror_scene_5_1798390268013.jpg"),
    os.path.join(ARTIFACT_DIR, "horror_scene_6_1798390272059.jpg"),
]

AUDIO = os.path.join(WORK_DIR, "horror_audio.wav")
ASS_PATH = os.path.join(WORK_DIR, "subtitles.ass")
OUTPUT_VIDEO = os.path.join(WORK_DIR, "horror_video_9x16_60s.mp4")

# Trending Reels/Shorts style ASS subtitles (1080x1920)
ASS_CONTENT = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,68,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,1,0,1,6,4,2,80,80,340,1
Style: RedHook,DejaVu Sans,76,&H003333FF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,2,0,1,7,5,2,70,70,350,1
Style: Timestamp,DejaVu Sans,44,&H002222EE,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,4,0,1,4,2,8,60,60,150,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,0:00:00.20,0:00:09.50,Timestamp,,0,0,0,,{\\fad(200,300)}● REC  03:07 AM
Dialogue: 0,0:00:00.30,0:00:04.80,RedHook,,0,0,0,,{\\fad(150,150)}AGAR RAAT 3 BAJE\\NTUMHE APNA HI NUMBER\\NCALL KARE...
Dialogue: 0,0:00:04.80,0:00:09.80,Default,,0,0,0,,{\\fad(150,200)}TOH {\\c&H003333FF&}MAT UTHANA.{\\c&H00FFFFFF&}
Dialogue: 0,0:00:10.30,0:00:15.00,Default,,0,0,0,,{\\fad(200,150)}Mujhe laga koi prank hai...
Dialogue: 0,0:00:15.00,0:00:19.80,Default,,0,0,0,,{\\fad(150,200)}...aur maine {\\c&H0000DDFF&}call utha liya.{\\c&H00FFFFFF&}
Dialogue: 0,0:00:20.30,0:00:25.20,Default,,0,0,0,,{\\fad(200,150)}Doosri taraf se sirf\\Nbhaari saansein aa rahi thi...
Dialogue: 0,0:00:25.20,0:00:29.80,Default,,0,0,0,,{\\fad(150,200)}...aur mere hi kamre ki\\Nclock ki {\\c&H003333FF&}tik-tik.{\\c&H00FFFFFF&}
Dialogue: 0,0:00:30.30,0:00:35.00,Default,,0,0,0,,{\\fad(200,150)}Phir usne dheere se kaha...
Dialogue: 0,0:00:35.00,0:00:39.80,RedHook,,0,0,0,,{\\fad(150,200)}"PEECHHE MAT MUDNA."
Dialogue: 0,0:00:40.30,0:00:45.20,Default,,0,0,0,,{\\fad(200,150)}Maine kaanpte hue\\Nmirror mein dekha...
Dialogue: 0,0:00:45.20,0:00:49.80,Default,,0,0,0,,{\\fad(150,200)}...darwaza andar se\\N{\\c&H003333FF&}band tha.{\\c&H00FFFFFF&}
Dialogue: 0,0:00:50.20,0:00:55.50,RedHook,,0,0,0,,{\\fad(100,150)}"CALL MAT KAATNA...\\NMAIN TUMHARE BED KE\\NNEECHE HOON."
Dialogue: 0,0:00:55.50,0:00:59.80,Default,,0,0,0,,{\\fad(150,400)}Follow karo agar\\Nraat mein akele ho.
"""

def build_video():
    with open(ASS_PATH, "w", encoding="utf-8") as f:
        f.write(ASS_CONTENT)

    clip_paths = []
    # Alternate smooth zoom-in and zoom-out Ken Burns for dynamic horror feel
    zoom_exprs = [
        "zoompan=z='min(zoom+0.0005,1.15)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1080x1920:fps=30",
        "zoompan=z='if(lte(zoom,1.0),1.14,max(1.0,zoom-0.00045))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.0006,1.18)':x='iw/2-(iw/zoom/2)':y='ih/3-(ih/zoom/3)':d=300:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.0007,1.20)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1080x1920:fps=30",
        "zoompan=z='if(lte(zoom,1.0),1.15,max(1.0,zoom-0.0005))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1080x1920:fps=30",
        "zoompan=z='min(zoom+0.0008,1.24)':x='iw/2-(iw/zoom/2)':y='ih*0.58-(ih/zoom*0.58)':d=300:s=1080x1920:fps=30",
    ]

    for i, img in enumerate(IMAGES):
        clip = os.path.join(WORK_DIR, f"clip_{i+1}.mp4")
        clip_paths.append(clip)
        vf = (
            f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
            f"{zoom_exprs[i]},"
            f"eq=contrast=1.08:brightness=-0.04:saturation=0.82,"
            f"vignette=PI/4.5,"
            f"fade=t=in:st=0:d=0.35,fade=t=out:st=9.65:d=0.35"
        )
        cmd = [
            "ffmpeg", "-y", "-loop", "1", "-i", img,
            "-vf", vf,
            "-t", "10",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "fast", "-crf", "22",
            clip
        ]
        print(f"Rendering clip {i+1}/6...")
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    concat_list = os.path.join(WORK_DIR, "clips.txt")
    with open(concat_list, "w") as f:
        for c in clip_paths:
            f.write(f"file '{c}'\n")

    cmd_final = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", concat_list,
        "-i", AUDIO,
        "-vf", f"ass={ASS_PATH}",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "medium", "-crf", "20",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest",
        OUTPUT_VIDEO
    ]
    print("Rendering final 60s 9:16 horror video with audio & captions...")
    subprocess.run(cmd_final, check=True)
    print(f"DONE! Saved to: {OUTPUT_VIDEO}")

if __name__ == "__main__":
    build_video()
