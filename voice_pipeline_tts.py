from faster_whisper import WhisperModel
import requests
import subprocess

model = WhisperModel("medium.en", compute_type="int8")

segments, _ = model.transcribe("input.wav")

user_text = " ".join([s.text for s in segments]).strip()
print("User:", user_text)

response = requests.post(
    "http://127.0.0.1:11434/api/generate",
    json={
        "model": "llama3",
        "prompt": user_text,
        "stream": False
    }
)

reply = response.json()["response"].strip()
print("Bot:", reply)

piper = subprocess.Popen(
    [
        "piper",
        "--model",
        "en_US-amy-medium.onnx",
        "--output_file",
        "response.wav"
    ],
    stdin=subprocess.PIPE
)

piper.communicate(reply.encode())

subprocess.run(
    ["ffplay", "-nodisp", "-autoexit", "response.wav"],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL
)
