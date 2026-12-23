
import soundfile as sf
import numpy as np

def load_audio(file_path):
    audio_data, sample_rate = sf.read(file_path)
    return audio_data, sample_rate


def get_audio_info(audio_data, sample_rate):
    duration = len(audio_data) / sample_rate

    print("Audio Information")
    print("-----------------")
    print("Sample Rate:", sample_rate, "Hz")
    print("Number of Samples:", len(audio_data))
    print("Duration:", round(duration, 2), "seconds")
    print("Data Shape:", audio_data.shape)
