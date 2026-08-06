from flask import Flask, render_template, request, send_file
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("ELEVEN_API_KEY")
VOICE_ID = os.getenv("VOICE_ID")

OUTPUT_FILE = "audio/output.mp3"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    text = request.form["text"]

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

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
    print("VOICE ID      :", VOICE_ID)
    print("TEXT          :", text)
    print("URL           :", url)

    try:
        response = requests.post(url, json=data, headers=headers)
        print("First 20 bytes:", response.content[:20])
        print("Length:", len(response.content))

        print("\n========== ELEVENLABS RESPONSE ==========")
        print("Status Code :", response.status_code)
        print("Content-Type:", response.headers.get("Content-Type"))

        # If API returned an error
        if response.status_code != 200:
            print("Error Response:")
            print(response.text)
            return response.text, response.status_code

        # Save the generated audio
        os.makedirs("audio", exist_ok=True)

        with open(OUTPUT_FILE, "wb") as f:
            f.write(response.content)

        file_size = os.path.getsize(OUTPUT_FILE)

        print("\n========== AUDIO FILE ==========")
        print("Saved:", OUTPUT_FILE)
        print("Size :", file_size, "bytes")

        if file_size == 0:
            return "Audio file is empty.", 500

        return send_file(OUTPUT_FILE, mimetype="audio/mpeg")

    except Exception as e:
        print("\n========== EXCEPTION ==========")
        print(str(e))
        return str(e), 500


if __name__ == "__main__":
    app.run(debug=True)