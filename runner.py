import threading
from core.update_stats import run_updater
from core.trends import get_trending_topics
from core.engine import generate_content
from core.media import create_media
from core.publish import publish_content
import time


def content_loop():

    while True:

        topics = get_trending_topics(3)

        for topic in topics:

            script = generate_content(topic)
            video = create_media(script)
            publish_content(video, topic)

        time.sleep(7200)


if __name__ == "__main__":

    threading.Thread(target=run_updater, daemon=True).start()
    content_loop()
