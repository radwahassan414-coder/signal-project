
import numpy as np
import soundfile as sf


# Load original audio
original_audio, original_rate = sf.read(
    "samples/original.wav"
)

# Load recovered audio
recovered_audio, recovered_rate = sf.read(
    "output/recovered_audio.wav"
)


# Compare sample rates
print("Sample Rate Comparison:")
print("Original:", original_rate)
print("Recovered:", recovered_rate)


# Compare audio shapes
print("\nAudio Shape Comparison:")
print("Original:", original_audio.shape)
print("Recovered:", recovered_audio.shape)


# Calculate Mean Squared Error
mse = np.mean(
    (original_audio - recovered_audio) ** 2
)

print("\nMean Squared Error:", mse)


# Final verification
if (
    original_rate == recovered_rate
    and original_audio.shape == recovered_audio.shape
    and np.array_equal(original_audio, recovered_audio)
):
    print("\nFinal Verification: PASSED")
    print("Audio signals are identical!")

else:
    print("\nFinal Verification: FAILED")
