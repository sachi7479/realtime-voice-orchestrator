from faster_whisper import WhisperModel

model = WhisperModel("medium.en", compute_type="int8")

segments, info = model.transcribe("input.wav")

for segment in segments:
    print(segment.text)
