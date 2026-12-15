import os
from crypto_engine.metadata_profiler import extract_metadata, calculate_privacy_risk

sample_dir = 'sample_data'
files = sorted([f for f in os.listdir(sample_dir) if f.endswith('.jpg')])

print(f"Testing {len(files)} sample evaluation images:")
print("-" * 110)
for f in files:
    path = os.path.join(sample_dir, f)
    meta = extract_metadata(path)
    risk = calculate_privacy_risk(meta)
    has_gps = meta.get('has_gps')
    lat = meta.get('latitude')
    lon = meta.get('longitude')
    camera = meta['raw_tags'].get('Model', 'No Model')
    score = risk['score']
    level = risk['level']
    gps_str = f"Lat: {lat}, Lon: {lon}" if has_gps else "No GPS"
    print(f"[{level:<13}] {f:<38} | Score: {score:3d}/100 | {camera:<25} | {gps_str}")
print("-" * 110)
