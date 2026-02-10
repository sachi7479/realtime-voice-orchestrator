import time
from core.orchestrator import VoiceOrchestrator

bot = VoiceOrchestrator()

print("Voice engine running (Ctrl+C to stop)")

while True:
    try:
        text = bot.transcribe_if_speech("input.wav")

        if not text:
            time.sleep(0.5)
            continue

        if bot.state == "SPEAKING":
            bot.stop_tts()

        print("User:", text)
        bot.state = "THINKING"

        reply = bot.think(text)
        print("Bot:", reply)

        bot.speak(reply)

        time.sleep(1)

    except KeyboardInterrupt:
        print("Shutting down voice engine")
        break
