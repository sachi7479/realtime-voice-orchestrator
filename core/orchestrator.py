import subprocess
import requests
from faster_whisper import WhisperModel
from audio.vad import VAD
from audio.buffer import audio_queue

class VoiceOrchestrator:

    def __init__(self):
        self.state = "LISTENING"
        self.tts_process = None
        self.asr = WhisperModel("medium.en", compute_type="int8")
        self.vad = VAD()

    def stop_tts(self):
        if self.tts_process and self.state == "SPEAKING":
            self.tts_process.kill()
            self.tts_process = None
            self.state = "INTERRUPTED"

    def has_audio_frames(self):
        return not audio_queue.empty()

    def transcribe_if_speech(self, wav_file):
        if not self.vad.has_speech(wav_file):
            return None
        segments, _ = self.asr.transcribe(wav_file)
        return " ".join([s.text for s in segments]).strip()

    def think(self, text):
        r = requests.post(
            "http://127.0.0.1:11434/api/generate",
            json={"model": "llama3", "prompt": text, "stream": False}
        )
        return r.json()["response"].strip()

    def speak(self, reply):
        self.state = "SPEAKING"
        self.tts_process = subprocess.Popen(
            [
                "piper",
                "--model",
                "en_US-amy-medium.onnx",
                "--output_file",
                "response.wav"
            ],
            stdin=subprocess.PIPE
        )
        self.tts_process.communicate(reply.encode())

        subprocess.run(
            ["ffplay", "-nodisp", "-autoexit", "response.wav"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        self.state = "LISTENING"
