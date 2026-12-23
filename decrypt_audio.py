
import os
import json
import numpy as np
import soundfile as sf

from encryption import decrypt_audio


OUTPUT_FOLDER = "output"


# Step 1: Read encrypted data
with open(os.path.join(OUTPUT_FOLDER, "encrypted.aes"), "rb") as file:
    encrypted_data = file.read()


# Step 2: Read secret key
with open(os.path.join(OUTPUT_FOLDER, "secret.key"), "rb") as file:
    key = file.read()


# Step 3: Read nonce
with open(os.path.join(OUTPUT_FOLDER, "nonce.bin"), "rb") as file:
    nonce = file.read()


# Step 4: Read audio metadata
with open(os.path.join(OUTPUT_FOLDER, "metadata.json"), "r") as file:
    metadata = json.load(file)


# Step 5: Decrypt audio
decrypted_bytes = decrypt_audio(
    key,
    nonce,
    encrypted_data
)


# Step 6: Reconstruct audio signal
audio_dtype = np.dtype(metadata["dtype"])
audio_shape = tuple(metadata["shape"])

decrypted_audio = np.frombuffer(
    decrypted_bytes,
    dtype=audio_dtype
).reshape(audio_shape)


# Step 7: Save recovered audio
sf.write(
    os.path.join(OUTPUT_FOLDER, "recovered_audio.wav"),
    decrypted_audio,
    metadata["sample_rate"]
)


print("Decryption completed successfully!")
print("Recovered audio saved successfully!")
print("Audio Shape:", decrypted_audio.shape)
print("Sample Rate:", metadata["sample_rate"])
