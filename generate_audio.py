
import numpy as np
import soundfile as sf
import os

sample_rate = 44100
duration = 5
frequency = 440

time = np.linspace(
    0, duration,
    int(sample_rate * duration),
    endpoint=False
)

audio = 0.5 * np.sin(2 * np.pi * frequency * time)

os.makedirs("samples", exist_ok=True)

sf.write("samples/original.wav", audio, sample_rate)

print("Audio file created successfully!")
