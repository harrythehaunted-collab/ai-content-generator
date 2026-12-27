import wave
import struct
import math
import random

SAMPLE_RATE = 44100
DURATION = 60.0
NUM_SAMPLES = int(SAMPLE_RATE * DURATION)

def clamp(x):
    return max(-1.0, min(1.0, x))

def generate_horror_audio(out_path):
    random.seed(42)
    samples = [0.0] * NUM_SAMPLES

    # 1. Deep eerie sub-bass drone + slow detuned rumble
    for i in range(NUM_SAMPLES):
        t = i / SAMPLE_RATE
        # Tension rises from 0 to 1 over 55s
        tension = min(1.0, t / 55.0)
        lfo = 0.5 + 0.5 * math.sin(2.0 * math.pi * 0.13 * t)
        drone = (
            0.22 * math.sin(2.0 * math.pi * 38.0 * t)
            + 0.18 * math.sin(2.0 * math.pi * (41.0 + 1.5 * math.sin(0.08 * t)) * t)
            + 0.08 * math.sin(2.0 * math.pi * 57.0 * t) * lfo
        )
        # Subtle dissonant metallic shimmer
        shimmer_amp = 0.015 + 0.045 * tension
        shimmer = shimmer_amp * math.sin(2.0 * math.pi * (622.25 + 6.0 * math.sin(0.25 * t)) * t) * (0.5 + 0.5 * math.sin(2.0 * math.pi * 0.21 * t))
        # Soft dark wind/room tone
        noise = (random.random() * 2.0 - 1.0) * (0.025 + 0.03 * tension)
        samples[i] = drone + shimmer + noise

    # 2. Hook: Eerie phone vibrate buzz at 0.5s - 3.5s
    for start in [0.5, 2.1]:
        s_idx = int(start * SAMPLE_RATE)
        e_idx = int((start + 0.85) * SAMPLE_RATE)
        for i in range(s_idx, min(e_idx, NUM_SAMPLES)):
            t = (i - s_idx) / SAMPLE_RATE
            env = math.sin(math.pi * t / 0.85)
            buzz = math.sin(2.0 * math.pi * 135.0 * t) + 0.5 * math.sin(2.0 * math.pi * 270.0 * t)
            samples[i] += 0.22 * env * buzz

    # 3. Clock ticking during Scene 3 (20s - 32s)
    for sec in range(20, 32):
        for half in [0.0, 0.5]:
            s_idx = int((sec + half) * SAMPLE_RATE)
            dur = 0.04
            for j in range(int(dur * SAMPLE_RATE)):
                if s_idx + j < NUM_SAMPLES:
                    dt = j / SAMPLE_RATE
                    env = math.exp(-dt * 120.0)
                    freq = 1800.0 if half == 0.0 else 1350.0
                    samples[s_idx + j] += 0.28 * env * math.sin(2.0 * math.pi * freq * dt)

    # 4. Muffled heartbeat that accelerates as story progresses
    def add_beat(t_sec, amp):
        for offset, freq, gain in [(0.0, 58.0, 1.0), (0.22, 48.0, 0.65)]:
            s_idx = int((t_sec + offset) * SAMPLE_RATE)
            for j in range(int(0.20 * SAMPLE_RATE)):
                if 0 <= s_idx + j < NUM_SAMPLES:
                    dt = j / SAMPLE_RATE
                    env = math.exp(-dt * 18.0) * math.sin(min(math.pi / 2, dt * 80.0))
                    samples[s_idx + j] += amp * gain * env * math.sin(2.0 * math.pi * freq * dt)

    beat_t = 4.0
    while beat_t < 58.0:
        if beat_t < 20.0:
            add_beat(beat_t, 0.30)
            beat_t += 1.15
        elif beat_t < 40.0:
            add_beat(beat_t, 0.42)
            beat_t += 0.85
        elif beat_t < 50.0:
            add_beat(beat_t, 0.55)
            beat_t += 0.62
        else:
            add_beat(beat_t, 0.65)
            beat_t += 0.50

    # 5. Horror riser (46s - 50s) + Twist sub-boom impact at 50.0s
    riser_s = int(46.0 * SAMPLE_RATE)
    riser_e = int(50.0 * SAMPLE_RATE)
    for i in range(riser_s, riser_e):
        p = (i - riser_s) / (riser_e - riser_s)
        t = i / SAMPLE_RATE
        freq = 120.0 + 780.0 * (p ** 2)
        samples[i] += 0.25 * (p ** 1.8) * math.sin(2.0 * math.pi * freq * t)

    boom_s = int(50.0 * SAMPLE_RATE)
    for j in range(int(2.5 * SAMPLE_RATE)):
        if boom_s + j < NUM_SAMPLES:
            dt = j / SAMPLE_RATE
            env = math.exp(-dt * 1.8)
            freq = 65.0 * math.exp(-dt * 0.9) + 28.0
            samples[boom_s + j] += 0.72 * env * math.sin(2.0 * math.pi * freq * dt)

    # 6. Fade in (0.4s) & fade out (1.2s)
    fade_in = int(0.4 * SAMPLE_RATE)
    fade_out = int(1.2 * SAMPLE_RATE)
    for i in range(fade_in):
        samples[i] *= i / fade_in
    for i in range(fade_out):
        samples[NUM_SAMPLES - 1 - i] *= i / fade_out

    # Normalize safely
    peak = max(abs(x) for x in samples) or 1.0
    scale = 0.88 / peak

    with wave.open(out_path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        frames = bytearray()
        for s in samples:
            val = int(clamp(s * scale) * 32767)
            frames.extend(struct.pack("<h", val))
        wf.writeframes(frames)
    print(f"Generated {out_path} ({DURATION:.1f}s)")

if __name__ == "__main__":
    generate_horror_audio("/home/antigravity/harrythehaunted-collab/ai-content-generator/horror_audio.wav")
