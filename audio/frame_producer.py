import wave
import time
from audio.buffer import audio_queue

def stream_wav(path):
    wf = wave.open(path, "rb")
    chunk = 1024

    while True:
        data = wf.readframes(chunk)
        if not data:
            wf.rewind()
            continue
        audio_queue.put(data)
        time.sleep(0.05)
