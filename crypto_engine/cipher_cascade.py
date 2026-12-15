import os
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

def generate_dek():
    """Generates a cryptographically secure 256-bit (32 bytes) symmetric key."""
    return os.urandom(32)

def generate_nonce():
    """Generates a 96-bit (12 bytes) standard GCM nonce."""
    return os.urandom(12)

def encrypt_media(data_bytes, dek=None, associated_data=None):
    """
    Encrypts media payload using AES-256-GCM.
    Returns:
        dek: 32 bytes raw key
        nonce: 12 bytes raw nonce
        ciphertext: raw ciphertext bytes (contains the 16-byte authentication tag at end)
        tag: extracted 16-byte GMAC tag
    """
    if dek is None:
        dek = generate_dek()
    nonce = generate_nonce()

    aesgcm = AESGCM(dek)
    # In cryptography's AESGCM, the returned ciphertext has the 16-byte auth tag appended
    encrypted_blob = aesgcm.encrypt(nonce, data_bytes, associated_data)
    
    # Extract tag (last 16 bytes) and ciphertext
    ciphertext = encrypted_blob[:-16]
    tag = encrypted_blob[-16:]

    return {
        "dek": dek,
        "nonce": nonce,
        "ciphertext": ciphertext,
        "tag": tag,
        "full_blob": encrypted_blob,
        "nonce_b64": base64.b64encode(nonce).decode('utf-8'),
        "tag_b64": base64.b64encode(tag).decode('utf-8'),
        "dek_b64": base64.b64encode(dek).decode('utf-8')
    }

def decrypt_media(encrypted_blob_or_parts, dek, associated_data=None):
    """
    Decrypts media payload using AES-256-GCM with strict authentication.
    Returns decrypted bytes or raises InvalidTag on tampering.
    """
    aesgcm = AESGCM(dek)
    
    if isinstance(encrypted_blob_or_parts, dict):
        nonce = encrypted_blob_or_parts['nonce']
        # Reconstruct full blob (ciphertext + tag)
        if 'full_blob' in encrypted_blob_or_parts:
            blob = encrypted_blob_or_parts['full_blob']
        else:
            blob = encrypted_blob_or_parts['ciphertext'] + encrypted_blob_or_parts['tag']
    else:
        raise ValueError("Invalid parameters passed to decrypt_media")

    try:
        decrypted_bytes = aesgcm.decrypt(nonce, blob, associated_data)
        return {
            "success": True,
            "data": decrypted_bytes,
            "error": None
        }
    except InvalidTag:
        return {
            "success": False,
            "data": None,
            "error": "TAMPER_DETECTED: Galois Authentication Tag verification failed. The ciphertext has been modified or corrupted."
        }
    except Exception as e:
        return {
            "success": False,
            "data": None,
            "error": f"DECRYPTION_ERROR: {str(e)}"
        }

def simulate_tampering(ciphertext_bytes, tag_bytes, bit_flip_index=10):
    """
    Tamper simulation utility for capstone demonstration.
    Flips one bit in the ciphertext to demonstrate cryptographic authentication defense.
    """
    mutated = bytearray(ciphertext_bytes)
    if bit_flip_index < len(mutated):
        mutated[bit_flip_index] ^= 0x01  # Flip least significant bit
    else:
        mutated[0] ^= 0x01
    
    tampered_blob = bytes(mutated) + tag_bytes
    return tampered_blob
