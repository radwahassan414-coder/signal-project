
import matplotlib.pyplot as plt
import numpy as np


def analyze_and_plot(original_audio, recovered_audio, sample_rate):

    # Convert stereo audio to mono if needed
    if original_audio.ndim > 1:
        original_audio = original_audio.mean(axis=1)

    if recovered_audio.ndim > 1:
        recovered_audio = recovered_audio.mean(axis=1)

    # Time axis
    time = np.arange(len(original_audio)) / sample_rate

    # Show only the first 0.02 seconds
    samples_to_show = int(0.02 * sample_rate)

    short_time = time[:samples_to_show]
    short_original = original_audio[:samples_to_show]
    short_recovered = recovered_audio[:samples_to_show]

    # Frequency analysis using FFT
    fft_data = np.fft.rfft(original_audio)

    frequencies = np.fft.rfftfreq(
        len(original_audio),
        1 / sample_rate
    )

    magnitude = np.abs(fft_data)

    # Find dominant frequency
    dominant_index = np.argmax(magnitude[1:]) + 1
    dominant_frequency = frequencies[dominant_index]

    # Calculate error
    error = original_audio - recovered_audio

    mse = np.mean(error ** 2)
    max_error = np.max(np.abs(error))

    print("\nFrequency Analysis")
    print("------------------")
    print("Dominant Frequency:",
          round(dominant_frequency, 2), "Hz")

    print("\nSignal Comparison Results")
    print("------------------------")
    print("Mean Squared Error:", mse)
    print("Maximum Absolute Error:", max_error)

    # Create dashboard
    fig, axes = plt.subplots(2, 2, figsize=(14, 8))

    # 1. Original Audio Signal
    axes[0, 0].plot(short_time, short_original)

    axes[0, 0].set_title(
        "Original Audio Signal"
    )

    axes[0, 0].set_xlabel("Time (seconds)")
    axes[0, 0].set_ylabel("Amplitude")
    axes[0, 0].grid()

    # 2. Frequency Spectrum
    axes[0, 1].plot(frequencies, magnitude)

    axes[0, 1].axvline(
        dominant_frequency,
        color="red",
        linestyle="--",
        label=f"{dominant_frequency:.2f} Hz"
    )

    axes[0, 1].set_xlim(0, 1000)

    axes[0, 1].set_title(
        "Frequency Spectrum"
    )

    axes[0, 1].set_xlabel("Frequency (Hz)")
    axes[0, 1].set_ylabel("Magnitude")
    axes[0, 1].legend()
    axes[0, 1].grid()

    # 3. Original vs Recovered Signal
    axes[1, 0].plot(
        short_time,
        short_original,
        label="Original Signal"
    )

    axes[1, 0].plot(
        short_time,
        short_recovered,
        linestyle="--",
        label="Recovered Signal"
    )

    axes[1, 0].set_title(
        "Original vs Recovered Signal"
    )

    axes[1, 0].set_xlabel("Time (seconds)")
    axes[1, 0].set_ylabel("Amplitude")
    axes[1, 0].legend()
    axes[1, 0].grid()

    # 4. Error Signal
    axes[1, 1].plot(time, error)

    axes[1, 1].set_title(
        "Error Signal"
    )

    axes[1, 1].set_xlabel("Time (seconds)")
    axes[1, 1].set_ylabel("Error Amplitude")
    axes[1, 1].grid()

    fig.suptitle(
        "Audio Signal Analysis Dashboard",
        fontsize=16
    )

    fig.tight_layout()
    plt.show()
