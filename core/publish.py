from core.monetization import generate_metadata, log_publish
from core.uploader import upload_video
from core.memory import store_video
from core.distribution import distribute


def publish_content(video, topic):

    title, description, tags = generate_metadata(topic)

    print("\n--- YOUTUBE UPLOAD ---")
    response = upload_video(video, title, description, tags)

    video_id = response.get("id")

    # MULTI PLATFORM
    distribute(video, title, description)

    store_video({
        "topic": topic,
        "title": title,
        "video_id": video_id,
        "views": 0,
        "likes": 0
    })

    log_publish(video, topic)
