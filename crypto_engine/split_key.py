import os
import time
import base64
import secrets
from database.models import get_db

def shard_dek(dek_bytes):
    """
    2-of-2 Secret Sharing Scheme using Information-Theoretic XOR Sharding.
    DEK = Shard_Token ⊕ Shard_Server
    """
    if len(dek_bytes) != 32:
        raise ValueError("DEK must be exactly 32 bytes for AES-256.")

    # Generate random 32-byte token shard
    shard_token = os.urandom(32)

    # Calculate server shard via byte-wise XOR
    shard_server = bytes(a ^ b for a, b in zip(dek_bytes, shard_token))

    return {
        "shard_token": shard_token,
        "shard_server": shard_server,
        "shard_token_b64": base64.urlsafe_b64encode(shard_token).decode('utf-8'),
        "shard_server_b64": base64.b64encode(shard_server).decode('utf-8')
    }

def reconstruct_dek(shard_token_bytes, shard_server_bytes):
    """
    Reconstructs the original 32-byte DEK by XORing both shards.
    """
    if len(shard_token_bytes) != 32 or len(shard_server_bytes) != 32:
        raise ValueError("Both shards must be exactly 32 bytes.")
    return bytes(a ^ b for a, b in zip(shard_token_bytes, shard_server_bytes))

def create_ephemeral_token(media_id, dek_bytes, nonce_bytes, tag_bytes, ciphertext_path, ttl_seconds=300, max_views=1, burn_on_read=1):
    """
    Creates an ephemeral token record in the database.
    Stores only the server shard (Shard B) and parameters.
    Returns:
        token_id: unique cryptographically random token identifier
        token_url_fragment: token_id + Shard A (for client-side reconstruction)
        expires_at: timestamp
    """
    shards = shard_dek(dek_bytes)
    token_id = secrets.token_hex(16)
    created_at = time.time()
    expires_at = created_at + int(ttl_seconds)

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO ephemeral_tokens (
            token_id, media_id, shard_server, nonce_b64, tag_b64, ciphertext_path,
            ttl_seconds, expires_at, max_views, view_count, is_shredded, burn_on_read, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 0, 0, ?, ?)
    ''', (
        token_id,
        media_id,
        shards["shard_server_b64"],
        base64.b64encode(nonce_bytes).decode('utf-8'),
        base64.b64encode(tag_bytes).decode('utf-8'),
        ciphertext_path,
        ttl_seconds,
        expires_at,
        max_views,
        burn_on_read,
        created_at
    ))
    conn.commit()
    conn.close()

    return {
        "token_id": token_id,
        "shard_token_b64": shards["shard_token_b64"],
        "expires_at": expires_at,
        "ttl_seconds": ttl_seconds,
        "burn_on_read": bool(burn_on_read)
    }

def validate_and_fetch_token(token_id):
    """
    Validates token status.
    Checks:
    1. Does token exist?
    2. Has it expired according to current time?
    3. Has it already been shredded or consumed?
    If expired or depleted, triggers cryptographic zeroization.
    """
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM ephemeral_tokens WHERE token_id = ?', (token_id,))
    row = cursor.fetchone()

    if not row:
        conn.close()
        return {"status": "INVALID", "message": "Access Token not found."}

    now = time.time()

    if row['is_shredded'] == 1:
        conn.close()
        return {
            "status": "SHREDDED",
            "message": "Key shard has been cryptographically destroyed. File is mathematically unrecoverable."
        }

    if now > row['expires_at']:
        # Trigger immediate zeroization
        shred_key_shard(token_id)
        conn.close()
        return {
            "status": "EXPIRED",
            "message": "Access window elapsed. Server key shard zeroized."
        }

    if row['view_count'] >= row['max_views']:
        shred_key_shard(token_id)
        conn.close()
        return {
            "status": "CONSUMED",
            "message": "One-time viewing threshold reached. Key shard destroyed."
        }

    # Increment view count
    new_views = row['view_count'] + 1
    cursor.execute('UPDATE ephemeral_tokens SET view_count = ? WHERE token_id = ?', (new_views, token_id))
    conn.commit()

    # If burn on read, immediately shred the key shard for future requests
    if row['burn_on_read'] == 1 and new_views >= row['max_views']:
        # Fetch current record before shredding
        record_data = dict(row)
        shred_key_shard(token_id)
        conn.close()
        return {
            "status": "VALID_LAST_VIEW",
            "record": record_data,
            "seconds_remaining": max(0, int(row['expires_at'] - now))
        }

    record_data = dict(row)
    conn.close()
    return {
        "status": "VALID",
        "record": record_data,
        "seconds_remaining": max(0, int(row['expires_at'] - now))
    }

def shred_key_shard(token_id):
    """
    Cryptographic Key Shredding / Zeroization.
    Overwrites the stored server shard with cryptographically pseudo-random noise/zeros
    and marks is_shredded = 1.
    """
    conn = get_db()
    cursor = conn.cursor()
    # Zeroize with 32 null bytes equivalent base64
    dead_bytes = base64.b64encode(os.urandom(32)).decode('utf-8')
    cursor.execute('''
        UPDATE ephemeral_tokens 
        SET shard_server = ?, is_shredded = 1 
        WHERE token_id = ?
    ''', (dead_bytes, token_id))
    conn.commit()
    conn.close()
    return True
