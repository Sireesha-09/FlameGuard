from detection.video_capture import start_video_stream
import requests


BOT_TOKEN = "8645363664:AAEdxjts9omBXLyrPekjAxfPfdM14Tr44bk"
CHAT_ID = "6269855599"
TELEGRAM_ENABLED = True


def send_telegram_alert(image_path):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"

    with open(image_path, "rb") as photo:
        response = requests.post(
            url,
            data={"chat_id": CHAT_ID},
            files={"photo": photo}
        )

    print("Telegram response:", response.text)
if __name__ == "__main__":
    start_video_stream()