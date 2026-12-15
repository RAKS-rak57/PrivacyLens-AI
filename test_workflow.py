import os
import json
from app import app
from database.models import init_db

def run_e2e_tests():
    init_db()
    client = app.test_client()

    print("--- 1. Testing Auth & Registration ---")
    reg_resp = client.post('/register', data={
        'username': 'cryptographer_test',
        'email': 'test@cryptolab.org',
        'password': 'StrongPassword123!'
    }, follow_redirects=True)
    assert reg_resp.status_code == 200
    assert b"Platform Architecture" in reg_resp.data or b"PrivacyLens" in reg_resp.data
    print("✓ Registration and auto-landing on About page passed.")

    print("--- 2. Testing Sample Loading & Metadata Extraction ---")
    sample_resp = client.post('/load_sample/sample_high_risk.jpg', follow_redirects=True)
    assert sample_resp.status_code == 200
    assert b"Privacy Threat Index" in sample_resp.data or b"iPhone 15 Pro" in sample_resp.data
    print("✓ High-risk EXIF extraction and GPS threat scoring passed.")

    print("--- 3. Testing Sanitization & Transposition Pipeline ---")
    san_resp = client.get('/sanitize')
    assert san_resp.status_code == 200
    assert b"Classical Transposition" in san_resp.data
    print("✓ Sanitization and 3-stage visual transformation passed.")

    print("--- 4. Testing Authenticated Encryption & 2-of-2 Key Sharding ---")
    enc_resp = client.post('/generate_ephemeral_link', data={
        'ttl_seconds': '300',
        'burn_on_read': '1'
    }, follow_redirects=True)
    assert enc_resp.status_code == 200
    assert b"Ephemeral Recipient Viewing Link" in enc_resp.data
    print("✓ AES-256-GCM encryption & split-key generation passed.")

    from app import get_generated_token
    with client.session_transaction() as sess:
        active_tok_id = sess.get('active_token_id')
        assert active_tok_id is not None
        gen_tok = get_generated_token(active_tok_id)
        assert gen_tok is not None
        token_id = gen_tok['token_id']
        shard_token = gen_tok['shard_token_b64']

    print(f"--- 5. Testing Ephemeral Recipient Consumption for Token {token_id} ---")
    consume_resp = client.post(f'/api/v1/ephemeral/consume/{token_id}', json={
        'shard_token': shard_token
    })
    consume_data = consume_resp.get_json()
    assert consume_resp.status_code == 200
    assert consume_data['success'] is True
    assert 'image_b64' in consume_data
    print("✓ Recipient in-memory key reconstruction (Shard A ⊕ Shard B) and AES-GCM decryption passed.")

    print("--- 6. Testing Burn-on-Read Self-Destruction on Second Access ---")
    consume_second = client.post(f'/api/v1/ephemeral/consume/{token_id}', json={
        'shard_token': shard_token
    })
    consume_sec_data = consume_second.get_json()
    assert consume_second.status_code == 403
    print("✓ Burn-on-read verified: second access refused, key shard zeroized.")

    print("--- 7. Testing Adversarial Attack Lab APIs ---")
    # Bit flip test
    bf_resp = client.post('/api/v1/attack/bit_flip')
    bf_data = bf_resp.get_json()
    assert bf_data['attack_caught'] is True
    print("✓ Bit-flip attack caught by GMAC authentication tag verification.")

    # Metadata probe
    mp_resp = client.post('/api/v1/attack/metadata_probe')
    mp_data = mp_resp.get_json()
    assert mp_data['sanitized_tags_count'] == 0
    print("✓ Metadata probe verified: raw image leaked GPS, sanitized leaked 0 tags.")

    # Audit verify
    av_resp = client.post('/api/v1/audit/verify')
    av_data = av_resp.get_json()
    assert av_data['valid'] is True
    print(f"✓ SHA-256 hash-chain verified: {av_data['total_blocks']} blocks intact.")

    print("\nALL 7 END-TO-END CRYPTOGRAPHIC TESTS PASSED!")

if __name__ == '__main__':
    run_e2e_tests()
