
import soundfile as sf

from visualization import analyze_and_plot


original_audio, sample_rate = sf.read(
    "samples/original.wav"
)

recovered_audio, recovered_rate = sf.read(
    "output/recovered_audio.wav"
)

if sample_rate != recovered_rate:
    print("Error: Sample rates do not match!")

elif original_audio.shape != recovered_audio.shape:
    print("Error: Audio shapes do not match!")

else:
    print("Audio files loaded successfully!")

    analyze_and_plot(
        original_audio,
        recovered_audio,
        sample_rate
    )
