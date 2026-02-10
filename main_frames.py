import threading
import time
from audio.frame_producer import stream_wav
from core.orchestrator import VoiceOrchestrator

bot = VoiceOrchestrator()

threading.Thread(target=stream_wav, args=("input.wav",), daemon=True).start()

print("Frame streaming engine started")

while True:
    try:
        if bot.has_audio_frames():

            if bot.state == "SPEAKING":
                bot.stop_tts()

            text = bot.transcribe_if_speech("input.wav")

            if not text:
                time.sleep(0.2)
                continue

            print("User:", text)

            bot.state = "THINKING"
            reply = bot.think(text)
            print("Bot:", reply)

            bot.speak(reply)

        time.sleep(0.1)

    except KeyboardInterrupt:
        print("Stopping engine")
        break
