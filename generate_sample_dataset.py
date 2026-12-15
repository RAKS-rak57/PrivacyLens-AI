import os
import json
from fractions import Fraction
import numpy as np
from PIL import Image, ExifTags

def create_sample_dataset():
    sample_dir = os.path.abspath('sample_data')
    static_sample_dir = os.path.abspath('static/img/sample_data')
    os.makedirs(sample_dir, exist_ok=True)
    os.makedirs(static_sample_dir, exist_ok=True)

    samples_config = [
        {
            "filename": "sample_01_iphone15_nyc.jpg",
            "title": "Times Square, New York, USA",
            "make": "Apple",
            "model": "iPhone 15 Pro Max",
            "software": "iOS 17.5.1 Camera Engine",
            "datetime": "2026:10:14 21:42:15",
            "artist": "Sarah Jenkins (Investigative Photojournalist)",
            "copyright": "Copyright 2026 Sarah Jenkins / Press Wire",
            "gps_lat_ref": "N",
            "gps_lat": (Fraction(40, 1), Fraction(45, 1), Fraction(288, 10)),   # 40 deg 45' 28.8" N -> 40.758000
            "gps_lon_ref": "W",
            "gps_lon": (Fraction(73, 1), Fraction(59, 1), Fraction(114, 10)),   # 73 deg 59' 11.4" W -> -73.986500
            "altitude": Fraction(15, 1),
            "theme": "nyc_neon"
        },
        {
            "filename": "sample_02_sony_a7rv_london.jpg",
            "title": "Tower Bridge, London, UK",
            "make": "Sony",
            "model": "ILCE-7RM5 (Alpha 7R V)",
            "software": "Sony Firmware v2.02 (FE 24-70mm F2.8 GM II)",
            "datetime": "2026:11:02 16:15:33",
            "artist": "David Sterling (London Press Bureau)",
            "copyright": "All Rights Reserved 2026",
            "gps_lat_ref": "N",
            "gps_lat": (Fraction(51, 1), Fraction(30, 1), Fraction(266, 10)),   # 51 deg 30' 26.6" N -> 51.507389
            "gps_lon_ref": "W",
            "gps_lon": (Fraction(0, 1), Fraction(7, 1), Fraction(400, 10)),     # 0 deg 7' 40.0" W -> -0.127778
            "altitude": Fraction(22, 1),
            "theme": "thames_dusk"
        },
        {
            "filename": "sample_03_canon_eos_r5_tokyo.jpg",
            "title": "Shibuya Crossing, Tokyo, Japan",
            "make": "Canon",
            "model": "Canon EOS R5",
            "software": "Canon Digital Photo Professional 4.18",
            "datetime": "2026:09:20 19:30:45",
            "artist": "Kenji Takahashi (Tokyo Urban Media)",
            "copyright": "Takahashi Studio Japan",
            "gps_lat_ref": "N",
            "gps_lat": (Fraction(35, 1), Fraction(39, 1), Fraction(340, 10)),   # 35 deg 39' 34.0" N -> 35.659444
            "gps_lon_ref": "E",
            "gps_lon": (Fraction(139, 1), Fraction(42, 1), Fraction(20, 10)),   # 139 deg 42' 2.0" E -> 139.700556
            "altitude": Fraction(34, 1),
            "theme": "tokyo_cyber"
        },
        {
            "filename": "sample_04_samsung_s24_paris.jpg",
            "title": "Eiffel Tower, Paris, France",
            "make": "Samsung",
            "model": "Galaxy S24 Ultra (SM-S928B)",
            "software": "One UI 6.1 Camera ISP",
            "datetime": "2026:08:15 20:05:12",
            "artist": "Marie Dupont (Parisian Chronicle)",
            "copyright": "Creative Commons Attribution 4.0",
            "gps_lat_ref": "N",
            "gps_lat": (Fraction(48, 1), Fraction(51, 1), Fraction(298, 10)),   # 48 deg 51' 29.8" N -> 48.858278
            "gps_lon_ref": "E",
            "gps_lon": (Fraction(2, 1), Fraction(17, 1), Fraction(402, 10)),    # 2 deg 17' 40.2" E -> 2.294500
            "altitude": Fraction(45, 1),
            "theme": "paris_sunset"
        },
        {
            "filename": "sample_05_pixel8_sydney.jpg",
            "title": "Sydney Opera House, Sydney, Australia",
            "make": "Google",
            "model": "Pixel 8 Pro",
            "software": "Android 14.0.0 (Google Camera v9.2)",
            "datetime": "2026:01:26 11:20:00",
            "artist": "Liam O'Connor (Oceania Travel Magazine)",
            "copyright": "Pacific Media Syndication",
            "gps_lat_ref": "S",
            "gps_lat": (Fraction(33, 1), Fraction(51, 1), Fraction(245, 10)),   # 33 deg 51' 24.5" S -> -33.856806
            "gps_lon_ref": "E",
            "gps_lon": (Fraction(151, 1), Fraction(12, 1), Fraction(547, 10)),  # 151 deg 12' 54.7" E -> 151.215194
            "altitude": Fraction(8, 1),
            "theme": "sydney_harbour"
        },
        {
            "filename": "sample_06_dji_drone_recon_nevada.jpg",
            "title": "Tactical Recon Zone, Nevada, USA",
            "make": "DJI",
            "model": "Mavic 3 Enterprise (Matrice 30T)",
            "software": "DJI Pilot v2.5.1 Enterprise Flight OS",
            "datetime": "2026:11:10 06:12:00",
            "artist": "Recon Wing Taskforce Bravo",
            "copyright": "RESTRICTED DEFENSE ASSET // EYES ONLY",
            "gps_lat_ref": "N",
            "gps_lat": (Fraction(37, 1), Fraction(14, 1), Fraction(60, 10)),    # 37 deg 14' 6.0" N -> 37.235000
            "gps_lon_ref": "W",
            "gps_lon": (Fraction(115, 1), Fraction(48, 1), Fraction(400, 10)),  # 115 deg 48' 40.0" W -> -115.811111
            "altitude": Fraction(420, 1),
            "theme": "desert_recon"
        },
        {
            "filename": "sample_07_nikon_z9_geneva_cern.jpg",
            "title": "CERN Large Hadron Collider, Geneva, Switzerland",
            "make": "Nikon",
            "model": "Nikon Z9 Flagship FX",
            "software": "Nikon Firmware v4.10 (NIKKOR Z 70-200mm f/2.8)",
            "datetime": "2026:07:04 15:45:22",
            "artist": "Dr. Elena Rostova (CERN High Energy Physics)",
            "copyright": "CERN Open Data Initiative",
            "gps_lat_ref": "N",
            "gps_lat": (Fraction(46, 1), Fraction(14, 1), Fraction(30, 10)),    # 46 deg 14' 3.0" N -> 46.234167
            "gps_lon_ref": "E",
            "gps_lon": (Fraction(6, 1), Fraction(3, 1), Fraction(190, 10)),     # 6 deg 3' 19.0" E -> 6.055278
            "altitude": Fraction(435, 1),
            "theme": "particle_ring"
        },
        {
            "filename": "sample_08_gopro_hero12_antarctica.jpg",
            "title": "McMurdo Research Station, Ross Island, Antarctica",
            "make": "GoPro",
            "model": "HERO12 Black",
            "software": "HD12.01.02.10.00 (Max Lens Mod 2.0)",
            "datetime": "2026:12:21 13:00:00",
            "artist": "International Polar Expedition 2026",
            "copyright": "Antarctic Treaty Scientific Reserve",
            "gps_lat_ref": "S",
            "gps_lat": (Fraction(77, 1), Fraction(50, 1), Fraction(470, 10)),   # 77 deg 50' 47.0" S -> -77.846389
            "gps_lon_ref": "E",
            "gps_lon": (Fraction(166, 1), Fraction(40, 1), Fraction(60, 10)),   # 166 deg 40' 6.0" E -> 166.668333
            "altitude": Fraction(24, 1),
            "theme": "polar_ice"
        },
        {
            "filename": "sample_09_leica_m11_berlin.jpg",
            "title": "Brandenburger Tor, Berlin, Germany",
            "make": "Leica Camera AG",
            "model": "Leica M11-P (Content Authentication Initiative)",
            "software": "Leica M Firmware v2.1.1 (Summilux-M 35mm)",
            "datetime": "2026:10:03 17:50:30",
            "artist": "Klaus Hoffmann (Documentary Archives)",
            "copyright": "Klaus Hoffmann Fine Art Photography",
            "gps_lat_ref": "N",
            "gps_lat": (Fraction(52, 1), Fraction(30, 1), Fraction(587, 10)),   # 52 deg 30' 58.7" N -> 52.516306
            "gps_lon_ref": "E",
            "gps_lon": (Fraction(13, 1), Fraction(22, 1), Fraction(397, 10)),   # 13 deg 22' 39.7" E -> 13.377694
            "altitude": Fraction(38, 1),
            "theme": "monochrome_berlin"
        },
        {
            "filename": "sample_10_fujifilm_xt5_agra.jpg",
            "title": "Taj Mahal, Agra, India",
            "make": "FUJIFILM",
            "model": "X-T5 (X-Trans CMOS 5 HR)",
            "software": "FUJIFILM X-T5 Ver.2.10 (Film Sim: Classic Chrome)",
            "datetime": "2026:11:15 07:10:18",
            "artist": "Rajesh Sharma (Heritage Conservation Trust)",
            "copyright": "Archaeological Survey of India Approved Media",
            "gps_lat_ref": "N",
            "gps_lat": (Fraction(27, 1), Fraction(10, 1), Fraction(300, 10)),   # 27 deg 10' 30.0" N -> 27.175000
            "gps_lon_ref": "E",
            "gps_lon": (Fraction(78, 1), Fraction(2, 1), Fraction(318, 10)),    # 78 deg 2' 31.8" E -> 78.042167
            "altitude": Fraction(171, 1),
            "theme": "agra_dawn"
        },
        # Bonus Samples for complete evaluation coverage:
        {
            "filename": "sample_11_indoor_no_gps.jpg",
            "title": "Confidential Corporate Meeting Room (Indoor - No GPS)",
            "make": "Apple",
            "model": "MacBook Pro (16-inch, Nov 2024)",
            "software": "macOS Sonoma 14.6 FaceTime HD Camera",
            "datetime": "2026:11:22 10:15:00",
            "artist": "Executive Boardroom A",
            "copyright": "Confidential Internal",
            "gps_lat_ref": None,
            "gps_lat": None,
            "gps_lon_ref": None,
            "gps_lon": None,
            "altitude": None,
            "theme": "indoor_neutral"
        },
        {
            "filename": "sample_12_sanitized_clean_baseline.jpg",
            "title": "Sanitized Clean Baseline (0 EXIF Tags)",
            "make": None,
            "model": None,
            "software": None,
            "datetime": None,
            "artist": None,
            "copyright": None,
            "gps_lat_ref": None,
            "gps_lat": None,
            "gps_lon_ref": None,
            "gps_lon": None,
            "altitude": None,
            "theme": "clean_geometric"
        }
    ]

    manifest = []

    for cfg in samples_config:
        w, h = 640, 480
        arr = np.zeros((h, w, 3), dtype=np.uint8)
        theme = cfg["theme"]

        # Procedurally generate unique attractive visuals for each sample
        for y in range(h):
            for x in range(w):
                if theme == "nyc_neon":
                    r = int(25 + 60 * np.sin(x / 50.0)**2 + 100 * (y / h))
                    g = int(10 + 30 * np.cos(y / 40.0)**2)
                    b = int(60 + 140 * np.sin((x + y) / 70.0)**2)
                elif theme == "thames_dusk":
                    r = int(15 + 45 * (y / h))
                    g = int(35 + 50 * (y / h))
                    b = int(70 + 80 * (1.0 - y / h))
                elif theme == "tokyo_cyber":
                    r = int(180 * (x / w) * (y / h))
                    g = int(20 + 80 * np.sin(x / 30.0)**2)
                    b = int(140 + 90 * np.cos(y / 30.0)**2)
                elif theme == "paris_sunset":
                    r = int(180 + 50 * (1.0 - y / h))
                    g = int(90 + 60 * (1.0 - y / h))
                    b = int(40 + 80 * (y / h))
                elif theme == "sydney_harbour":
                    r = int(10 + 40 * (x / w))
                    g = int(80 + 90 * (y / h))
                    b = int(150 + 80 * (y / h))
                elif theme == "desert_recon":
                    r = int(160 + 50 * (y / h))
                    g = int(130 + 40 * (x / w))
                    b = int(70 + 30 * np.sin((x+y)/40.0)**2)
                elif theme == "particle_ring":
                    dx = x - w/2
                    dy = y - h/2
                    dist = np.sqrt(dx*dx + dy*dy)
                    ring = int(150 * np.sin(dist / 20.0)**2)
                    r = int(20 + ring * 0.4)
                    g = int(40 + ring * 0.7)
                    b = int(100 + ring)
                elif theme == "polar_ice":
                    val = int(170 + 70 * (y / h) + 15 * np.sin(x / 25.0))
                    r = min(255, val - 10)
                    g = min(255, val + 5)
                    b = min(255, val + 15)
                elif theme == "monochrome_berlin":
                    gray = int(30 + 180 * (x / w) * (1.0 - y / h) + 30 * np.cos((x-y)/30.0)**2)
                    r = g = b = min(255, max(0, gray))
                elif theme == "agra_dawn":
                    r = int(210 + 35 * np.sin(x / 40.0))
                    g = int(130 + 50 * (y / h))
                    b = int(90 + 70 * (1.0 - y / h))
                elif theme == "indoor_neutral":
                    r = int(70 + 40 * (x / w))
                    g = int(75 + 35 * (y / h))
                    b = int(85 + 30 * ((x+y) / (w+h)))
                else: # clean_geometric
                    r = int(50 + 120 * ((x // 40) % 2))
                    g = int(80 + 100 * ((y // 40) % 2))
                    b = int(140 + 80 * (((x+y) // 40) % 2))

                arr[y, x] = [min(255, max(0, r)), min(255, max(0, g)), min(255, max(0, b))]

        img = Image.fromarray(arr)
        exif = img.getexif()

        # Add EXIF tags if configured
        if cfg["make"]:
            exif[0x010F] = cfg["make"]
        if cfg["model"]:
            exif[0x0110] = cfg["model"]
        if cfg["software"]:
            exif[0x0131] = cfg["software"]
        if cfg["datetime"]:
            exif[0x0132] = cfg["datetime"]
        if cfg["artist"]:
            exif[0x013B] = cfg["artist"]
        if cfg["copyright"]:
            exif[0x8298] = cfg["copyright"]

        # Add GPS Info if configured
        calc_lat = None
        calc_lon = None
        if cfg["gps_lat"] and cfg["gps_lon"]:
            gps_ifd = exif.get_ifd(ExifTags.IFD.GPSInfo)
            gps_ifd[1] = cfg["gps_lat_ref"]
            gps_ifd[2] = cfg["gps_lat"]
            gps_ifd[3] = cfg["gps_lon_ref"]
            gps_ifd[4] = cfg["gps_lon"]
            if cfg["altitude"]:
                gps_ifd[5] = 0 # Above sea level
                gps_ifd[6] = cfg["altitude"]

            # Compute decimal degrees for manifest
            d_lat = float(cfg["gps_lat"][0]) + float(cfg["gps_lat"][1])/60.0 + float(cfg["gps_lat"][2])/3600.0
            if cfg["gps_lat_ref"] == 'S':
                d_lat = -d_lat
            d_lon = float(cfg["gps_lon"][0]) + float(cfg["gps_lon"][1])/60.0 + float(cfg["gps_lon"][2])/3600.0
            if cfg["gps_lon_ref"] == 'W':
                d_lon = -d_lon
            calc_lat = round(d_lat, 6)
            calc_lon = round(d_lon, 6)

        # Save to sample_data and static/img/sample_data
        dst1 = os.path.join(sample_dir, cfg["filename"])
        dst2 = os.path.join(static_sample_dir, cfg["filename"])

        if cfg["make"] or cfg["gps_lat"]:
            img.save(dst1, 'JPEG', exif=exif, quality=95)
            img.save(dst2, 'JPEG', exif=exif, quality=95)
        else:
            img.save(dst1, 'JPEG', quality=95)
            img.save(dst2, 'JPEG', quality=95)

        manifest.append({
            "filename": cfg["filename"],
            "title": cfg["title"],
            "camera": f"{cfg['make']} {cfg['model']}" if cfg["make"] else "None",
            "software": cfg["software"],
            "timestamp": cfg["datetime"],
            "artist": cfg["artist"],
            "has_gps": (calc_lat is not None),
            "decimal_latitude": calc_lat,
            "decimal_longitude": calc_lon,
            "dms_lat": f"{float(cfg['gps_lat'][0]):.0f}° {float(cfg['gps_lat'][1]):.0f}' {float(cfg['gps_lat'][2]):.1f}\" {cfg['gps_lat_ref']}" if cfg["gps_lat"] else "N/A",
            "dms_lon": f"{float(cfg['gps_lon'][0]):.0f}° {float(cfg['gps_lon'][1]):.0f}' {float(cfg['gps_lon'][2]):.1f}\" {cfg['gps_lon_ref']}" if cfg["gps_lon"] else "N/A",
            "altitude_meters": float(cfg["altitude"]) if cfg["altitude"] else None,
            "expected_threat_score": 100 if calc_lat else (45 if cfg["make"] else 0)
        })
        print(f"Created: {cfg['filename']} -> GPS: {calc_lat}, {calc_lon} (Camera: {cfg['make']})")

    # Save metadata manifest JSON
    manifest_path = os.path.join(sample_dir, 'metadata_manifest.json')
    with open(manifest_path, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2)
    print(f"Manifest written to: {manifest_path}")

    # Generate Markdown documentation for evaluation committee
    md_path = os.path.join(sample_dir, 'README.md')
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write("# PrivacyLens: Evaluation Sample Dataset\n\n")
        f.write("This directory contains **12 evaluation sample images** with diverse EXIF metadata, camera hardware profiles, and global GPS coordinates for testing the PrivacyLens cryptographic pipeline.\n\n")
        f.write("| File | Title / Scenario | Device & Software | GPS Coordinates (DMS & Decimal) | Expected Threat Score |\n")
        f.write("| :--- | :--- | :--- | :--- | :--- |\n")
        for m in manifest:
            gps_str = f"`{m['dms_lat']}`, `{m['dms_lon']}`<br>({m['decimal_latitude']}, {m['decimal_longitude']})" if m['has_gps'] else "*No GPS (Indoor)*"
            f.write(f"| **{m['filename']}** | {m['title']} | {m['camera']}<br>*{m['software']}* | {gps_str} | **{m['expected_threat_score']}/100** |\n")
        f.write("\n\n### How to Test in PrivacyLens:\n")
        f.write("1. Open the PrivacyLens web app (`http://127.0.0.1:5000/studio` or `http://127.0.0.1:5000/sanitize`).\n")
        f.write("2. Upload any image from `sample_data/`.\n")
        f.write("3. Inspect the **Metadata Profiler HUD** to view extracted GPS coordinates, camera serials, and privacy threat breakdown.\n")
        f.write("4. Execute **Sanitization & 2D Transposition** to verify 100% metadata destruction ($D_H = 0$).\n")
        f.write("5. Encrypt with AES-256-GCM and verify ephemeral 2-of-2 split-key sharing.\n")
    print(f"README written to: {md_path}")

if __name__ == '__main__':
    create_sample_dataset()
