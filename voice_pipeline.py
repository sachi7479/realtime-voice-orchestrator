from faster_whisper import WhisperModel
import requests

model = WhisperModel("medium.en", compute_type="int8")

segments, info = model.transcribe("input.wav")

user_text = ""
for segment in segments:
    user_text += segment.text + " "

print("User:", user_text.strip())

response = requests.post(
    "http://127.0.0.1:11434/api/generate",
    json={
        "model": "llama3",
        "prompt": user_text.strip(),
        "stream": False
    }
)

reply = response.json()["response"]

print("Bot:", reply)
