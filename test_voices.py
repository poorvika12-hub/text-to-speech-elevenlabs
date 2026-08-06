import os
import requests
from dotenv import load_dotenv

load_dotenv()

headers = {
    "xi-api-key": os.getenv("ELEVEN_API_KEY")
}

response = requests.get(
    "https://api.elevenlabs.io/v1/voices",
    headers=headers
)

print(response.status_code)
print(response.json())