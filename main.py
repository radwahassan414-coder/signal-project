
import os
import json
import numpy as np
import soundfile as sf

from audio_processing import load_audio, get_audio_info
from encryption import encrypt_audio, decrypt_audio


# Project paths
INPUT_FILE = "samples/original.wav"
OUTPUT_FOLDER = "output"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)


# Step 1: Load original audio
audio_data, sample_rate = load_audio(INPUT_FILE)

get_audio_info(audio_data, sample_rate)


# Step 2: Display audio sample values
print("\nAudio Sample Values:")
print(audio_data[:20])

print("\nMinimum Amplitude:", np.min(audio_data))
print("Maximum Amplitude:", np.max(audio_data))


# Step 3: Save audio metadata
metadata = {
    "sample_rate": sample_rate,
    "dtype": str(audio_data.dtype),
    "shape": list(audio_data.shape)
}

with open(os.path.join(OUTPUT_FOLDER, "metadata.json"), "w") as file:
    json.dump(metadata, file, indent=4)


# Step 4: Convert audio to bytes
audio_bytes = audio_data.tobytes()


# Step 5: Encrypt audio using AES-256-GCM
key, nonce, encrypted_data = encrypt_audio(audio_bytes)


# Step 6: Save encrypted files
with open(os.path.join(OUTPUT_FOLDER, "encrypted.aes"), "wb") as file:
    file.write(encrypted_data)

with open(os.path.join(OUTPUT_FOLDER, "secret.key"), "wb") as file:
    file.write(key)

with open(os.path.join(OUTPUT_FOLDER, "nonce.bin"), "wb") as file:
    file.write(nonce)

print("\nEncryption completed successfully!")


# Step 7: Read saved encrypted files
with open(os.path.join(OUTPUT_FOLDER, "encrypted.aes"), "rb") as file:
    encrypted_data = file.read()

with open(os.path.join(OUTPUT_FOLDER, "secret.key"), "rb") as file:
    key = file.read()

with open(os.path.join(OUTPUT_FOLDER, "nonce.bin"), "rb") as file:
    nonce = file.read()

with open(os.path.join(OUTPUT_FOLDER, "metadata.json"), "r") as file:
    metadata = json.load(file)


# Step 8: Decrypt audio
decrypted_bytes = decrypt_audio(
    key,
    nonce,
    encrypted_data
)


# Step 9: Reconstruct audio
audio_dtype = np.dtype(metadata["dtype"])
audio_shape = tuple(metadata["shape"])

decrypted_audio = np.frombuffer(
    decrypted_bytes,
    dtype=audio_dtype
).reshape(audio_shape)

decrypted_sample_rate = metadata["sample_rate"]


# Step 10: Save decrypted audio
sf.write(
    os.path.join(OUTPUT_FOLDER, "decrypted.wav"),
    decrypted_audio,
    decrypted_sample_rate,
    subtype="FLOAT"
)


# Step 11: Verify original and decrypted data
if np.array_equal(audio_data, decrypted_audio):
    print("\nVerification: PASSED")
    print("Original and decrypted audio are identical!")

else:
    print("\nVerification: FAILED")


print("\nAll operations completed successfully!")
