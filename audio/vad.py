import torch
import numpy as np
from silero_vad import get_speech_timestamps, read_audio

class VAD:
    def __init__(self):
        self.model, self.utils = torch.hub.load(
            repo_or_dir='snakers4/silero-vad',
            model='silero_vad',
            force_reload=False
        )
        self.get_speech_timestamps = self.utils[0]

    def has_speech(self, wav_path):
        audio = read_audio(wav_path, sampling_rate=16000)
        speech = self.get_speech_timestamps(audio, self.model)
        return len(speech) > 0
