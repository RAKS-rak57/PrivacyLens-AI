import sqlite3
import os
import hashlib
import json
import time

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'privacylens.db')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()

    # Users Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            rsa_public_key TEXT,
            rsa_private_key_enc TEXT,
            created_at REAL NOT NULL
        )
    ''')

    # Media Records Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS media_records (
            id TEXT PRIMARY KEY,
            user_id INTEGER,
            original_filename TEXT NOT NULL,
            file_size INTEGER,
            risk_score INTEGER,
            exif_json TEXT,
            vault_payload TEXT,
            sha256_original TEXT,
            sha256_sanitized TEXT,
            has_gps INTEGER DEFAULT 0,
            sanitized_path TEXT,
            created_at REAL NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')

    # Ephemeral Access Tokens & Split-Key Store
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ephemeral_tokens (
            token_id TEXT PRIMARY KEY,
            media_id TEXT NOT NULL,
            shard_server TEXT NOT NULL,
            nonce_b64 TEXT NOT NULL,
            tag_b64 TEXT NOT NULL,
            ciphertext_path TEXT NOT NULL,
            ttl_seconds INTEGER NOT NULL,
            expires_at REAL NOT NULL,
            max_views INTEGER DEFAULT 1,
            view_count INTEGER DEFAULT 0,
            is_shredded INTEGER DEFAULT 0,
            burn_on_read INTEGER DEFAULT 1,
            created_at REAL NOT NULL,
            FOREIGN KEY (media_id) REFERENCES media_records(id)
        )
    ''')

    # Cryptographic Hash-Chain Audit Ledger
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS audit_ledger (
            block_index INTEGER PRIMARY KEY,
            prev_hash TEXT NOT NULL,
            event_type TEXT NOT NULL,
            event_data TEXT NOT NULL,
            timestamp REAL NOT NULL,
            block_hash TEXT NOT NULL
        )
    ''')

    conn.commit()

    # Initialize Genesis Block if ledger is empty
    cursor.execute('SELECT COUNT(*) FROM audit_ledger')
    if cursor.fetchone()[0] == 0:
        genesis_prev = "0" * 64
        genesis_event = "GENESIS_INITIALIZATION"
        genesis_data = json.dumps({"message": "PrivacyLens Cryptographic Ledger Initialized", "protocol": "TAAC-v1.0"})
        genesis_ts = time.time()
        genesis_payload = f"{0}:{genesis_prev}:{genesis_event}:{genesis_data}:{genesis_ts}"
        genesis_hash = hashlib.sha256(genesis_payload.encode('utf-8')).hexdigest()

        cursor.execute('''
            INSERT INTO audit_ledger (block_index, prev_hash, event_type, event_data, timestamp, block_hash)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (0, genesis_prev, genesis_event, genesis_data, genesis_ts, genesis_hash))
        conn.commit()

    conn.close()

if __name__ == '__main__':
    init_db()
    print("Database initialized successfully with Genesis Block.")
