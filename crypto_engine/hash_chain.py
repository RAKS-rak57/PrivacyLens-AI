import json
import time
import hashlib
from database.models import get_db

def compute_block_hash(block_index, prev_hash, event_type, event_data_str, timestamp):
    """
    Computes deterministic SHA-256 block hash according to the chain protocol.
    H_i = SHA-256(index || prev_hash || event_type || event_data || timestamp)
    """
    payload = f"{block_index}:{prev_hash}:{event_type}:{event_data_str}:{timestamp}"
    return hashlib.sha256(payload.encode('utf-8')).hexdigest()

def record_audit_event(event_type, event_data_dict):
    """
    Appends an immutable audit event block to the cryptographic ledger.
    """
    conn = get_db()
    cursor = conn.cursor()

    # Get the latest block
    cursor.execute('SELECT block_index, block_hash FROM audit_ledger ORDER BY block_index DESC LIMIT 1')
    latest = cursor.fetchone()

    if latest:
        next_index = latest['block_index'] + 1
        prev_hash = latest['block_hash']
    else:
        next_index = 0
        prev_hash = "0" * 64

    event_data_str = json.dumps(event_data_dict, sort_keys=True)
    ts = time.time()
    block_hash = compute_block_hash(next_index, prev_hash, event_type, event_data_str, ts)

    cursor.execute('''
        INSERT INTO audit_ledger (block_index, prev_hash, event_type, event_data, timestamp, block_hash)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (next_index, prev_hash, event_type, event_data_str, ts, block_hash))
    conn.commit()
    conn.close()

    return {
        "block_index": next_index,
        "block_hash": block_hash,
        "prev_hash": prev_hash,
        "event_type": event_type,
        "timestamp": ts
    }

def verify_audit_ledger():
    """
    Performs full mathematical verification across the entire audit chain.
    Detects any unauthorized modification, deletion, or backdating.
    """
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM audit_ledger ORDER BY block_index ASC')
    blocks = cursor.fetchall()
    conn.close()

    if not blocks:
        return {"valid": False, "total_blocks": 0, "message": "Ledger is empty."}

    expected_prev = "0" * 64

    for i, b in enumerate(blocks):
        # 1. Verify previous hash pointer
        if b['prev_hash'] != expected_prev:
            return {
                "valid": False,
                "total_blocks": len(blocks),
                "tampered_block_index": b['block_index'],
                "error_reason": f"Hash Pointer Discontinuity at Block #{b['block_index']}. Expected {expected_prev[:12]}..., found {b['prev_hash'][:12]}...",
                "status": "TAMPER_DETECTED"
            }

        # 2. Recompute and verify block hash
        recomputed = compute_block_hash(
            b['block_index'],
            b['prev_hash'],
            b['event_type'],
            b['event_data'],
            b['timestamp']
        )

        if recomputed != b['block_hash']:
            return {
                "valid": False,
                "total_blocks": len(blocks),
                "tampered_block_index": b['block_index'],
                "error_reason": f"Payload Tampering Detected at Block #{b['block_index']}. Stored Hash does not match recomputed SHA-256 digest.",
                "status": "DATA_CORRUPTED"
            }

        expected_prev = b['block_hash']

    return {
        "valid": True,
        "total_blocks": len(blocks),
        "latest_block_hash": blocks[-1]['block_hash'],
        "status": "CHAIN_INTEGRITY_VERIFIED",
        "message": f"All {len(blocks)} blocks successfully verified. Zero tampering detected."
    }

def simulate_ledger_tampering(target_block_index):
    """
    Simulates a database breach where an attacker attempts to alter a logged event.
    """
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM audit_ledger WHERE block_index = ?', (target_block_index,))
    target = cursor.fetchone()

    if not target:
        conn.close()
        return {"success": False, "message": "Block index not found"}

    # Alter the event data illicitly without recalculating hash
    modified_data = json.dumps({"tampered": True, "attacker": "Unauthorized_Actor", "original_event": target['event_type']})
    cursor.execute('''
        UPDATE audit_ledger 
        SET event_data = ? 
        WHERE block_index = ?
    ''', (modified_data, target_block_index))
    conn.commit()
    conn.close()

    return {
        "success": True,
        "tampered_block_index": target_block_index,
        "message": f"Block #{target_block_index} data has been maliciously modified in SQLite."
    }
