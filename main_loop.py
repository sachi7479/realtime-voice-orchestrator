from core.orchestrator import VoiceOrchestrator

bot = VoiceOrchestrator()

while True:

    text = bot.transcribe("input.wav")

    if not text:
        continue

    print("User:", text)

    if bot.state == "SPEAKING":
        bot.interrupt()

    bot.state = "THINKING"
    reply = bot.think(text)

    print("Bot:", reply)

    bot.speak(reply)
