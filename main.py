# main.py — Phase 2 (echo only)
import os
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

load_dotenv()
app = App(token=os.getenv("SLACK_BOT_TOKEN"))

@app.message("")
def handle_message(message, say):
    user = message.get("user", "unknown")
    text = message.get("text", "").strip()
    if not text:
        return
    say(f"Hi <@{user}>! I received your message: {text}")

@app.event("app_mention")
def handle_mention(event, say):
    user = event.get("user", "unknown")
    text = " ".join(
        w for w in event.get("text", "").split()
        if not w.startswith("<@")
    ).strip()
    if text:
        say(f"Hi <@{user}>! I received: {text}. Stay tuned!")
    else:
        say(f"Hi <@{user}>! Ask me a question.")

if __name__ == "__main__":
    print("InsightBot starting...")
    handler = SocketModeHandler(app, os.getenv("SLACK_APP_TOKEN"))
    handler.start()
