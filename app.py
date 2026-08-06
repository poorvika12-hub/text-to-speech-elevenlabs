from flask import Flask, render_template, request, send_file
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("ELEVEN_API_KEY")

OUTPUT_FILE = "audio/output.mp3"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    text = request.form["text"]

    # Voice selected from dropdown
    voice_id = request.form["voice"]

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

    headers = {
        "Accept": "audio/mpeg",
        "xi-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    data = {
        "text": text,
        "model_id": "eleven_multilingual_v2"
    }

    print("\n========== ELEVENLABS REQUEST ==========")
    print("API KEY FOUND :", "YES" if API_KEY else "NO")
    print("VOICE ID      :", voice_id)
    print("TEXT          :", text)
    print("URL           :", url)

    try:

        response = requests.post(url, json=data, headers=headers)

        print("\n========== ELEVENLABS RESPONSE ==========")
        print("Status Code :", response.status_code)
        print("Content-Type:", response.headers.get("Content-Type"))

        if response.status_code != 200:
            print(response.text)
            return response.text, response.status_code

        os.makedirs("audio", exist_ok=True)

        with open(OUTPUT_FILE, "wb") as f:
            f.write(response.content)

        print("\n========== AUDIO FILE ==========")
        print("Saved:", OUTPUT_FILE)
        print("Size :", os.path.getsize(OUTPUT_FILE), "bytes")

        return send_file(OUTPUT_FILE, mimetype="audio/mpeg")

    except Exception as e:
        print(e)
        return str(e), 500


if __name__ == "__main__":
    app.run(debug=True)