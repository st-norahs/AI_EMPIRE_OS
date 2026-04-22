import os
import textwrap
from moviepy.editor import *
from PIL import Image, ImageDraw, ImageFont
from config import AUDIO, VIDEO

# -----------------------------
# CLEAN SCRIPT
# -----------------------------
def clean_script(script):
    return (
        script.replace("Hook:", "")
              .replace("Problem:", "")
              .replace("Insight:", "")
              .replace("Payoff:", "")
              .replace("CTA:", "")
              .strip()
    )

# -----------------------------
# SPLIT INTO SCENES
# -----------------------------
def build_scenes(text):
    sentences = text.split(".")
    scenes = [s.strip() for s in sentences if len(s.strip()) > 15]
    return scenes[:6] if scenes else ["AI is changing everything"]

# -----------------------------
# TEXT FRAME GENERATOR
# -----------------------------
def make_text_clip(text, duration, size=(1080, 1920)):

    img = Image.new("RGB", size, color=(0, 0, 0))
    draw = ImageDraw.Draw(img)

    wrapped = textwrap.fill(text, width=28)

    draw.text((60, size[1]//2), wrapped, fill="white")

    temp_path = "output/temp_frame.jpg"
    img.save(temp_path)

    return ImageClip(temp_path).set_duration(duration)

# -----------------------------
# MAIN MEDIA PIPELINE
# -----------------------------
def create_media(script):

    os.makedirs(AUDIO, exist_ok=True)
    os.makedirs(VIDEO, exist_ok=True)
    os.makedirs("output", exist_ok=True)

    print("VIDEO ENGINE V1 ACTIVE")

    script = clean_script(script)
    scenes = build_scenes(script)

    # fallback silent audio (until voice upgrade)
    audio_path = os.path.join(AUDIO, "voice.mp3")
    with open(audio_path, "wb") as f:
        f.write(b"")

    clips = []

    scene_duration = 3  # seconds per scene

    for scene in scenes:
        clip = make_text_clip(scene, scene_duration)
        clips.append(clip)

    video = concatenate_videoclips(clips, method="compose")

    output_path = os.path.join(VIDEO, "final.mp4")

    video.write_videofile(
        output_path,
        fps=24,
        codec="libx264",
        audio=False
    )

    print("VIDEO RENDER COMPLETE")

    return output_path
