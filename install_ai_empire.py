import os

# -----------------------------
# AI EMPIRE OS INSTALLER v1
# -----------------------------

def get_base():
    # Prefer D drive
    if os.path.exists("D:\\"):
        return "D:\\AI_EMPIRE_OS"

    # fallback external drives
    for letter in "EFGHIJKLMNOPQRSTUVWXYZ":
        if os.path.exists(f"{letter}:\\"):
            return f"{letter}:\\AI_EMPIRE_OS"

    raise Exception("No suitable drive found")


BASE = get_base()

FOLDERS = [
    "core",
    "runtime",
    "output/audio",
    "output/video",
    "assets"
]


FILES = {
    "runtime/state.json": "{}",
    "runtime/logs.txt": "",

    "config.py": """
import os
BASE = os.path.dirname(os.path.abspath(__file__))

OUTPUT = os.path.join(BASE, "output")
RUNTIME = os.path.join(BASE, "runtime")
AUDIO = os.path.join(OUTPUT, "audio")
VIDEO = os.path.join(OUTPUT, "video")
""",

    "runner.py": """
from core.engine import generate_content
from core.media import create_media
from core.publish import publish_content

TOPICS = [
    "AI is replacing jobs faster than expected",
    "Passive income automation systems",
    "Digital wealth shift happening silently"
]

def run():
    print("AI EMPIRE OS RUNNING")

    for topic in TOPICS:
        script = generate_content(topic)
        video = create_media(script)
        publish_content(video, topic)

if __name__ == "__main__":
    run()
"""
}


def create_structure():
    print(f"\n[INSTALLING AI EMPIRE OS] -> {BASE}\n")

    for folder in FOLDERS:
        path = os.path.join(BASE, folder)
        os.makedirs(path, exist_ok=True)
        print("[OK]", folder)


def write_files():
    for path, content in FILES.items():
        full = os.path.join(BASE, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)

        with open(full, "w", encoding="utf-8") as f:
            f.write(content.strip())

        print("[WRITE]", path)


def install():
    create_structure()
    write_files()

    print("\nINSTALL COMPLETE")
    print("RUN:")
    print(f"cd {BASE}")
    print("python runner.py")


if __name__ == "__main__":
    install()