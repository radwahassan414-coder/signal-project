
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def encrypt_audio(audio_data):
    key = AESGCM.generate_key(bit_length=256)
    aes = AESGCM(key)

    nonce = os.urandom(12)
    encrypted_data = aes.encrypt(nonce, audio_data, None)

    return key, nonce, encrypted_data


def decrypt_audio(key, nonce, encrypted_data):
    aes = AESGCM(key)
    decrypted_data = aes.decrypt(nonce, encrypted_data, None)

    return decrypted_data
