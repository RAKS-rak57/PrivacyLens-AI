# PrivacyLens: Sensitive Metadata Protection & Temporary Access Control for Digital Media

A high-performance cryptographic security web application engineered for the **CSA51: Cryptography and Network Security** capstone course.

PrivacyLens addresses the vulnerability of digital media metadata leakage (GPS telemetry, hardware serials, temporal fingerprints) by implementing a multi-layered cryptographic pipeline:
1. **Metadata Profiler & Risk Engine**: Scans binary EXIF headers and calculates an automated Privacy Threat Index (0–100).
2. **Deterministic Sanitization & Classical Transposition**: Strips 100% of EXIF markers (`APP1`, `tEXt`) and applies a key-driven 2D pixel spatial permutation pre-processing layer (*Syllabus Unit 1*).
3. **Authenticated Media Encryption (AES-256-GCM)**: High-speed symmetric diffusion with 128-bit Galois Message Authentication Code (GMAC) to guarantee ciphertext integrity (*Syllabus Unit 2*).
4. **2-of-2 Ephemeral Split-Key Self-Destruction**: The 256-bit Data Encryption Key ($DEK$) is sharded ($DEK = K_{\text{token}} \oplus K_{\text{server}}$). Upon link expiration or single view, the server zeroizes $K_{\text{server}}$, making decryption mathematically impossible (*Syllabus Units 2 & 4*).
5. **Tamper-Evident SHA-256 Hash Chain Ledger**: All operations and access attempts are appended to an immutable cryptographic ledger verified by hash-pointer continuity (*Syllabus Unit 3*).
6. **Interactive Cryptographic Attack Simulation Lab**: Live demonstrations of bit-flipping attacks, post-expiry brute force entropy limits, OSINT metadata harvesting, and database tampering detection.

---

## 🚀 Quick Start Guide

### 1. Prerequisites
Ensure Python 3.10+ is installed. The application uses the following libraries:
- `Flask`
- `cryptography`
- `Pillow`
- `numpy`

### 2. Launch the Application
Run the Flask server:
```bash
python app.py
```
Open your browser and navigate to:
```
http://127.0.0.1:5000
```

---

## 🎨 Design System & UI
The frontend features a luxury dark obsidian theme with glowing amber accents (`#e5a95d`), glassmorphism cards (`backdrop-filter: blur(28px)`), and Dribbble-style specular hover gloss sweeps.

### Page Flow:
1. **Authentication (`/auth`)**: Register an account. An **RSA-2048 keypair** is automatically generated for your account.
2. **About Us (`/about`)**: The landing page immediately after login, explaining the architecture, 5 modules, and syllabus alignment.
3. **Metadata Profiler (`/studio`)**: Upload photos or click one of the instant test specimens (e.g. *iPhone 15 Pro with NYC GPS*).
4. **Sanitization Studio (`/sanitize`)**: Visual 3-stage transformation (Raw $\rightarrow$ Classical Transposition $\rightarrow$ Sanitized Asset).
5. **Encrypt & Split-Key (`/encrypt_share`)**: Configure TTL (1 min, 5 min, etc.) and Burn-on-Read, producing an ephemeral viewing URL.
6. **Ephemeral Viewer (`/view/<token_id>#key=...`)**: Recipient view with dynamic countdown timer and in-memory decryption.
7. **Attack Simulation Lab (`/attack_lab`)**: Interactive adversarial testing center.
8. **Cryptographic Audit Dashboard (`/audit`)**: Real-time SHA-256 ledger monitoring and one-click integrity verification.

---

## 🔬 Running the Cryptographic Verification Test Suite
To execute the automated end-to-end cryptographic test suite:
```bash
python test_workflow.py
```
This tests all 7 stages including in-memory key reconstruction, GMAC bit-flip tamper rejection, burn-on-read key shredding, and ledger verification.
