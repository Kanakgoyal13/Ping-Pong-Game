import wave, struct, math, os

def make_tone(filename, freq):
    framerate = 44100
    amplitude = 32767
    duration = 0.12  # 120 milliseconds
    nframes = int(duration * framerate)
    with wave.open(filename, "w") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(framerate)
        for i in range(nframes):
            value = int(amplitude * math.sin(2 * math.pi * freq * i / framerate))
            f.writeframesraw(struct.pack("<h", value))

os.makedirs("sounds", exist_ok=True)
make_tone("sounds/paddle_hit.wav", 600)
make_tone("sounds/wall_bounce.wav", 400)
make_tone("sounds/score.wav", 800)

print("✅ Sound files generated successfully!")
