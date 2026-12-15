import json
import base64
from PIL import Image, ExifTags
from PIL.ExifTags import TAGS, GPSTAGS
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization

def to_serializable(val):
    """Recursively converts IFDRational, tuples, bytes, and custom classes to JSON serializable objects."""
    if isinstance(val, (int, float, str, bool)) or val is None:
        return val
    if isinstance(val, bytes):
        try:
            return val.decode('utf-8', errors='ignore').strip('\x00')
        except Exception:
            return base64.b64encode(val).decode('utf-8')
    if hasattr(val, 'numerator') and hasattr(val, 'denominator'):
        try:
            return float(val.numerator) / float(val.denominator) if val.denominator != 0 else 0.0
        except Exception:
            return str(val)
    if isinstance(val, (tuple, list)):
        return [to_serializable(x) for x in val]
    if isinstance(val, dict):
        return {str(k): to_serializable(v) for k, v in val.items()}
    return str(val)

def dms_to_decimal(dms, ref):
    """Convert degrees, minutes, seconds rational tuple to decimal degrees."""
    try:
        degrees = float(to_serializable(dms[0]))
        minutes = float(to_serializable(dms[1]))
        seconds = float(to_serializable(dms[2]))
        decimal = degrees + (minutes / 60.0) + (seconds / 3600.0)
        if ref in ['S', 'W']:
            decimal = -decimal
        return round(decimal, 6)
    except Exception:
        return None

def extract_metadata(image_path):
    """
    Extracts all standard and GPS EXIF metadata from an image.
    Returns clean dictionary with human-readable keys and categorized findings.
    """
    raw_tags = {}
    gps_info = {}

    try:
        with Image.open(image_path) as img:
            exif = img.getexif()
            if exif:
                for tag_id, value in exif.items():
                    tag_name = TAGS.get(tag_id, str(tag_id))
                    raw_tags[tag_name] = to_serializable(value)

                # Check for GPS IFD
                gps_ifd = exif.get_ifd(ExifTags.IFD.GPSInfo)
                if gps_ifd:
                    for key, val in gps_ifd.items():
                        sub_tag = GPSTAGS.get(key, str(key))
                        gps_info[sub_tag] = to_serializable(val)

    except Exception as e:
        raw_tags["Error"] = f"Extraction partial error: {str(e)}"

    # Parse GPS coordinates if present
    lat = None
    lon = None
    if gps_info:
        lat_dms = gps_info.get('GPSLatitude')
        lat_ref = gps_info.get('GPSLatitudeRef', 'N')
        lon_dms = gps_info.get('GPSLongitude')
        lon_ref = gps_info.get('GPSLongitudeRef', 'E')

        if lat_dms and lat_ref and isinstance(lat_dms, (list, tuple)) and len(lat_dms) >= 3:
            lat = dms_to_decimal(lat_dms, lat_ref)
        if lon_dms and lon_ref and isinstance(lon_dms, (list, tuple)) and len(lon_dms) >= 3:
            lon = dms_to_decimal(lon_dms, lon_ref)

    return {
        "raw_tags": raw_tags,
        "gps_info": gps_info,
        "latitude": lat,
        "longitude": lon,
        "has_gps": (lat is not None and lon is not None)
    }

def calculate_privacy_risk(metadata_dict):
    """
    Calculates a privacy threat score (0 to 100) and vulnerability breakdown.
    """
    score = 0
    threats = []

    has_gps = metadata_dict.get("has_gps", False)
    raw = metadata_dict.get("raw_tags", {})

    if has_gps:
        score += 45
        threats.append({
            "category": "PHYSICAL_LOCATION_LEAK",
            "severity": "CRITICAL",
            "weight": 45,
            "description": f"Precise GPS coordinates discovered ({metadata_dict.get('latitude')}, {metadata_dict.get('longitude')}). Allows exact stalking and geofencing."
        })

    # Device identification
    device_fields = [k for k in raw if any(w in k.lower() for w in ['make', 'model', 'lens', 'serial', 'uniqueid'])]
    if device_fields:
        score += 20
        details = ", ".join([f"{k}: {raw[k]}" for k in device_fields[:3]])
        threats.append({
            "category": "HARDWARE_FINGERPRINT",
            "severity": "HIGH",
            "weight": 20,
            "description": f"Hardware identity markers detected ({details}). Enables hardware fingerprinting."
        })

    # Timestamp
    time_fields = [k for k in raw if 'date' in k.lower() or 'time' in k.lower()]
    if time_fields:
        score += 15
        threats.append({
            "category": "TEMPORAL_TRACKING",
            "severity": "MEDIUM",
            "weight": 15,
            "description": f"Original capture timestamps found ({raw.get(time_fields[0])}). Reveals user behavioral patterns."
        })

    # Software / environment
    soft_fields = [k for k in raw if 'software' in k.lower() or 'host' in k.lower() or 'firmware' in k.lower()]
    if soft_fields:
        score += 10
        threats.append({
            "category": "ENVIRONMENT_MAPPING",
            "severity": "MEDIUM",
            "weight": 10,
            "description": f"Software versions exposed ({raw.get(soft_fields[0])}). Useful for targeted vulnerability exploits."
        })

    # Identity / Author
    author_fields = [k for k in raw if 'artist' in k.lower() or 'author' in k.lower() or 'copyright' in k.lower() or 'owner' in k.lower()]
    if author_fields:
        score += 10
        threats.append({
            "category": "IDENTITY_ATTRIBUTION",
            "severity": "LOW",
            "weight": 10,
            "description": f"Creator attribution metadata detected ({raw.get(author_fields[0])}). Discloses personal identity."
        })

    score = min(100, max(5, score if threats else 5))
    
    if score >= 70:
        level = "CRITICAL RISK"
        badge = "badge-danger"
    elif score >= 40:
        level = "ELEVATED RISK"
        badge = "badge-warning"
    else:
        level = "LOW RISK"
        badge = "badge-success"

    return {
        "score": score,
        "level": level,
        "badge": badge,
        "threats": threats,
        "total_tags_found": len(raw)
    }

def create_encrypted_metadata_vault(metadata_json_str, public_key_pem):
    """
    Dual-State Architecture:
    Encrypts the full original metadata JSON string using the Owner's RSA Public Key
    with RSA-OAEP padding (SHA-256).
    Produces base64-encoded ciphertext for forensic storage.
    """
    try:
        public_key = serialization.load_pem_public_key(public_key_pem.encode('utf-8'))
        raw_bytes = metadata_json_str.encode('utf-8')

        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        import os

        aes_key = os.urandom(32)
        nonce = os.urandom(12)
        aesgcm = AESGCM(aes_key)
        encrypted_metadata = aesgcm.encrypt(nonce, raw_bytes, None)

        enc_key = public_key.encrypt(
            aes_key,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )

        vault_bundle = {
            "enc_key_b64": base64.b64encode(enc_key).decode('utf-8'),
            "nonce_b64": base64.b64encode(nonce).decode('utf-8'),
            "ciphertext_b64": base64.b64encode(encrypted_metadata).decode('utf-8')
        }
        return json.dumps(vault_bundle)
    except Exception as e:
        return json.dumps({"error": f"Vault encapsulation error: {str(e)}"})

def decrypt_metadata_vault(vault_json_str, private_key_pem):
    """
    Decrypts the Owner's Encrypted Metadata Vault using their RSA Private Key.
    """
    try:
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        private_key = serialization.load_pem_private_key(private_key_pem.encode('utf-8'), password=None)
        vault_bundle = json.loads(vault_json_str)

        enc_key = base64.b64decode(vault_bundle["enc_key_b64"])
        nonce = base64.b64decode(vault_bundle["nonce_b64"])
        ciphertext = base64.b64decode(vault_bundle["ciphertext_b64"])

        aes_key = private_key.decrypt(
            enc_key,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )

        aesgcm = AESGCM(aes_key)
        decrypted_bytes = aesgcm.decrypt(nonce, ciphertext, None)
        return json.loads(decrypted_bytes.decode('utf-8'))
    except Exception as e:
        return {"error": f"Decryption failed: {str(e)}"}
