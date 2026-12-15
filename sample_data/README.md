# PrivacyLens: Evaluation Sample Dataset

This directory contains **12 evaluation sample images** with diverse EXIF metadata, camera hardware profiles, and global GPS coordinates for testing the PrivacyLens cryptographic pipeline.

| File | Title / Scenario | Device & Software | GPS Coordinates (DMS & Decimal) | Expected Threat Score |
| :--- | :--- | :--- | :--- | :--- |
| **sample_01_iphone15_nyc.jpg** | Times Square, New York, USA | Apple iPhone 15 Pro Max<br>*iOS 17.5.1 Camera Engine* | `40° 45' 28.8" N`, `73° 59' 11.4" W`<br>(40.758, -73.9865) | **100/100** |
| **sample_02_sony_a7rv_london.jpg** | Tower Bridge, London, UK | Sony ILCE-7RM5 (Alpha 7R V)<br>*Sony Firmware v2.02 (FE 24-70mm F2.8 GM II)* | `51° 30' 26.6" N`, `0° 7' 40.0" W`<br>(51.507389, -0.127778) | **100/100** |
| **sample_03_canon_eos_r5_tokyo.jpg** | Shibuya Crossing, Tokyo, Japan | Canon Canon EOS R5<br>*Canon Digital Photo Professional 4.18* | `35° 39' 34.0" N`, `139° 42' 2.0" E`<br>(35.659444, 139.700556) | **100/100** |
| **sample_04_samsung_s24_paris.jpg** | Eiffel Tower, Paris, France | Samsung Galaxy S24 Ultra (SM-S928B)<br>*One UI 6.1 Camera ISP* | `48° 51' 29.8" N`, `2° 17' 40.2" E`<br>(48.858278, 2.2945) | **100/100** |
| **sample_05_pixel8_sydney.jpg** | Sydney Opera House, Sydney, Australia | Google Pixel 8 Pro<br>*Android 14.0.0 (Google Camera v9.2)* | `33° 51' 24.5" S`, `151° 12' 54.7" E`<br>(-33.856806, 151.215194) | **100/100** |
| **sample_06_dji_drone_recon_nevada.jpg** | Tactical Recon Zone, Nevada, USA | DJI Mavic 3 Enterprise (Matrice 30T)<br>*DJI Pilot v2.5.1 Enterprise Flight OS* | `37° 14' 6.0" N`, `115° 48' 40.0" W`<br>(37.235, -115.811111) | **100/100** |
| **sample_07_nikon_z9_geneva_cern.jpg** | CERN Large Hadron Collider, Geneva, Switzerland | Nikon Nikon Z9 Flagship FX<br>*Nikon Firmware v4.10 (NIKKOR Z 70-200mm f/2.8)* | `46° 14' 3.0" N`, `6° 3' 19.0" E`<br>(46.234167, 6.055278) | **100/100** |
| **sample_08_gopro_hero12_antarctica.jpg** | McMurdo Research Station, Ross Island, Antarctica | GoPro HERO12 Black<br>*HD12.01.02.10.00 (Max Lens Mod 2.0)* | `77° 50' 47.0" S`, `166° 40' 6.0" E`<br>(-77.846389, 166.668333) | **100/100** |
| **sample_09_leica_m11_berlin.jpg** | Brandenburger Tor, Berlin, Germany | Leica Camera AG Leica M11-P (Content Authentication Initiative)<br>*Leica M Firmware v2.1.1 (Summilux-M 35mm)* | `52° 30' 58.7" N`, `13° 22' 39.7" E`<br>(52.516306, 13.377694) | **100/100** |
| **sample_10_fujifilm_xt5_agra.jpg** | Taj Mahal, Agra, India | FUJIFILM X-T5 (X-Trans CMOS 5 HR)<br>*FUJIFILM X-T5 Ver.2.10 (Film Sim: Classic Chrome)* | `27° 10' 30.0" N`, `78° 2' 31.8" E`<br>(27.175, 78.042167) | **100/100** |
| **sample_11_indoor_no_gps.jpg** | Confidential Corporate Meeting Room (Indoor - No GPS) | Apple MacBook Pro (16-inch, Nov 2024)<br>*macOS Sonoma 14.6 FaceTime HD Camera* | *No GPS (Indoor)* | **45/100** |
| **sample_12_sanitized_clean_baseline.jpg** | Sanitized Clean Baseline (0 EXIF Tags) | None<br>*None* | *No GPS (Indoor)* | **0/100** |


### How to Test in PrivacyLens:
1. Open the PrivacyLens web app (`http://127.0.0.1:5000/studio` or `http://127.0.0.1:5000/sanitize`).
2. Upload any image from `sample_data/`.
3. Inspect the **Metadata Profiler HUD** to view extracted GPS coordinates, camera serials, and privacy threat breakdown.
4. Execute **Sanitization & 2D Transposition** to verify 100% metadata destruction ($D_H = 0$).
5. Encrypt with AES-256-GCM and verify ephemeral 2-of-2 split-key sharing.
