import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs('diagrams', exist_ok=True)

# Styling palette
C_DARK_BLUE = '#0F2B48'
C_MID_BLUE  = '#1A4A75'
C_LIGHT_BG  = '#F4F7FB'
C_CARD_BG   = '#FFFFFF'
C_BORDER    = '#CBD8E6'
C_AMBER     = '#D97706'
C_AMBER_BG  = '#FEF3C7'
C_GREEN     = '#059669'
C_GREEN_BG  = '#D1FAE5'
C_RED       = '#DC2626'
C_RED_BG    = '#FEE2E2'
C_TEXT_MAIN = '#0F172A'
C_TEXT_MUTED= '#475569'

def create_rounded_box(ax, x, y, w, h, bg_color, border_color, border_width=1.5, radius=0.03):
    box = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=bg_color,
        edgecolor=border_color,
        linewidth=border_width,
        zorder=2
    )
    ax.add_patch(box)
    return box

# ==============================================================================
# DIAGRAM 0: COMPLETE END-TO-END ARCHITECTURAL DIAGRAM
# ==============================================================================
def generate_master_architecture():
    fig, ax = plt.subplots(figsize=(18, 12), dpi=220)
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 12)
    ax.axis('off')
    fig.patch.set_facecolor('#EEF2F6')

    # Top Title Header Banner
    create_rounded_box(ax, 0.5, 10.9, 17.0, 0.9, C_DARK_BLUE, '#0A1C30', 2, 0.04)
    ax.text(9.0, 11.45, "PrivacyLens: End-to-End Cryptographic Architecture & System Blueprint", 
            ha='center', va='center', color='white', fontsize=17, fontweight='bold')
    ax.text(9.0, 11.1, "Deterministic Metadata Neutralization | TAAC Cascade | 2-of-2 Ephemeral Split-Key | SHA-256 Chained Audit", 
            ha='center', va='center', color='#CBD5E1', fontsize=11)

    # TIER 1: Presentation Tier
    create_rounded_box(ax, 0.5, 8.8, 17.0, 1.8, '#FFFFFF', C_BORDER, 1.5, 0.03)
    create_rounded_box(ax, 0.5, 10.1, 17.0, 0.5, '#1E3A8A', '#1E3A8A', 1, 0.02)
    ax.text(1.0, 10.35, "TIER 1: Client Presentation Tier (Glassmorphism Web Dashboard)", 
            va='center', color='white', fontsize=11.5, fontweight='bold')

    ui_modules = [
        ("Identity & Auth", "RSA-2048 Keypair Minting\nPBKDF2-SHA256 Derivation", 0.8, 8.95, 2.5),
        ("Metadata Profiler", "Binary EXIF Scanner\nGPS Threat Index (0-100)", 3.5, 8.95, 2.5),
        ("Sanitization Studio", "3-Stage Visual Pipeline\nTransposition Pre-processor", 6.2, 8.95, 2.6),
        ("Encrypt & Share", "AES-256-GCM AEAD\n2-of-2 Split-Key Config", 9.0, 8.95, 2.5),
        ("Recipient Viewer", "In-Memory RAM Decrypt\nLive Countdown Timer", 11.7, 8.95, 2.5),
        ("Attack Simulation", "Bit-Flip / Tamper Lab\nZeroized Entropy Test", 14.4, 8.95, 2.8),
    ]
    for title, desc, x, y, w in ui_modules:
        create_rounded_box(ax, x, y, w, 1.0, '#F8FAFC', '#94A3B8', 1, 0.02)
        ax.text(x + w/2, y + 0.72, title, ha='center', va='center', color=C_TEXT_MAIN, fontsize=10, fontweight='bold')
        ax.text(x + w/2, y + 0.35, desc, ha='center', va='center', color=C_TEXT_MUTED, fontsize=8.5)

    ax.annotate('', xy=(9.0, 8.4), xytext=(9.0, 8.8),
                arrowprops=dict(arrowstyle="<->", color=C_DARK_BLUE, lw=2.5))
    ax.text(9.2, 8.6, "RESTful JSON APIs / Binary Stream Handlers", color=C_TEXT_MUTED, fontsize=9, fontweight='semibold')

    # TIER 2: Core Engine
    create_rounded_box(ax, 0.5, 5.6, 17.0, 2.8, '#FFFFFF', C_BORDER, 1.5, 0.03)
    create_rounded_box(ax, 0.5, 7.9, 17.0, 0.5, '#0E7490', '#0E7490', 1, 0.02)
    ax.text(1.0, 8.15, "TIER 2: PrivacyLens Core Cryptographic Engine & Pipeline", 
            va='center', color='white', fontsize=11.5, fontweight='bold')

    engine_pillars = [
        ("MODULE 1\nMetadata Risk Engine", "• Binary IFD/EXIF Parsing\n• GPS Decimal Derivation\n• Threat Scoring (0-100)\n• RSA-OAEP Owner Vault", 0.8, 5.8, 3.0, C_RED_BG, C_RED),
        ("MODULE 2\nSanitization & Transpose", "• APP1 Segment Purging\n• 2D Matrix Block Permutation\n• Anti-Stego Scrubbing\n• pHash & SSIM Verification", 4.1, 5.8, 3.0, C_GREEN_BG, C_GREEN),
        ("MODULE 3\nAuthenticated Cipher", "• AES-256 in GCM Mode\n• 96-bit Nonce / IV Generation\n• 128-bit GMAC Tag (GHASH)\n• Galois Field GF(2^128) Math", 7.4, 5.8, 3.0, '#E0F2FE', '#0284C7'),
        ("MODULE 4\nEphemeral Split-Key", "• 2-of-2 Secret Sharding\n• DEK = K_token XOR K_server\n• Shannon Information Secrecy\n• Memory Zeroization Shred", 10.7, 5.8, 3.0, C_AMBER_BG, C_AMBER),
        ("MODULE 5\nHash-Chain Ledger", "• SHA-256 Block Chaining\n• H_i = SHA256(i || H_prev || ...)\n• Immutable Audit Trail\n• Real-Time Tamper Detection", 14.0, 5.8, 3.2, '#EDE9FE', '#7C3AED'),
    ]
    for title, desc, x, y, w, bg, border in engine_pillars:
        create_rounded_box(ax, x, y, w, 1.9, bg, border, 1.5, 0.02)
        ax.text(x + w/2, y + 1.55, title, ha='center', va='center', color=border, fontsize=9.5, fontweight='bold')
        ax.text(x + 0.15, y + 0.75, desc, ha='left', va='center', color=C_TEXT_MAIN, fontsize=8.5, linespacing=1.3)

    ax.annotate('', xy=(9.0, 5.2), xytext=(9.0, 5.6),
                arrowprops=dict(arrowstyle="<->", color=C_DARK_BLUE, lw=2.5))
    ax.text(9.2, 5.4, "Ephemeral Key Distribution & Ciphertext Flow", color=C_TEXT_MUTED, fontsize=9, fontweight='semibold')

    # TIER 3: Cryptographic Protocol
    create_rounded_box(ax, 0.5, 2.7, 17.0, 2.5, '#FFFFFF', C_BORDER, 1.5, 0.03)
    create_rounded_box(ax, 0.5, 4.7, 17.0, 0.5, '#15803D', '#15803D', 1, 0.02)
    ax.text(1.0, 4.95, "TIER 3: Cryptographic Protocol Operations & Self-Destruction Lifecycle", 
            va='center', color='white', fontsize=11.5, fontweight='bold')

    p_steps = [
        ("1. Key Ingestion", "Generate 256-bit DEK\nEncrypt Raster Payload", 0.8, 2.9, 2.4),
        ("2. XOR Sharding", "Shard A: K_token (URL #)\nShard B: K_server (TTL)", 3.5, 2.9, 2.7),
        ("3. Ephemeral Link", "Transmit URL to Recipient\n(Server blind to Shard A)", 6.5, 2.9, 2.8),
        ("4. RAM Decrypt", "Reconstruct: K_tok XOR K_srv\nStream to Canvas Blob", 9.6, 2.9, 2.8),
        ("5. Zeroization", "TTL Expiry / Burn-on-Read\nServer Shard Wiped to 0x00", 12.7, 2.9, 2.8),
        ("6. Impossibility", "2^256 Entropy Wall\nDecryption Denied", 15.8, 2.9, 1.5),
    ]
    for i, (title, desc, x, y, w) in enumerate(p_steps):
        create_rounded_box(ax, x, y, w, 1.6, '#F8FAFC', '#64748B', 1, 0.02)
        ax.text(x + w/2, y + 1.25, title, ha='center', va='center', color=C_DARK_BLUE, fontsize=9, fontweight='bold')
        ax.text(x + w/2, y + 0.65, desc, ha='center', va='center', color=C_TEXT_MUTED, fontsize=8, linespacing=1.2)
        if i < len(p_steps) - 1:
            ax.annotate('', xy=(x + w + 0.2, y + 0.8), xytext=(x + w, y + 0.8),
                        arrowprops=dict(arrowstyle="->", color=C_AMBER, lw=2))

    ax.annotate('', xy=(9.0, 2.3), xytext=(9.0, 2.7),
                arrowprops=dict(arrowstyle="<->", color=C_DARK_BLUE, lw=2.5))

    # TIER 4: Persistence Tier
    create_rounded_box(ax, 0.5, 0.4, 17.0, 1.9, '#FFFFFF', C_BORDER, 1.5, 0.03)
    create_rounded_box(ax, 0.5, 1.8, 17.0, 0.5, '#334155', '#334155', 1, 0.02)
    ax.text(1.0, 2.05, "TIER 4: Cryptographic Persistence, Vault Storage & Immutable Ledger", 
            va='center', color='white', fontsize=11.5, fontweight='bold')

    db_cards = [
        ("SQLite Database (privacylens.db)", "Tables: users, media_records,\nephemeral_tokens, audit_ledger", 0.8, 0.55, 4.8),
        ("Encrypted Media Vault (/vault/)", "AES-256-GCM Ciphertext Binary Blobs\n(enc_*.bin) isolated from raw media", 5.9, 0.55, 5.2),
        ("Owner RSA Provenance Vault", "Asymmetrically sealed metadata records\n(Accessible only via Owner Private Key)", 11.4, 0.55, 5.8),
    ]
    for title, desc, x, y, w in db_cards:
        create_rounded_box(ax, x, y, w, 1.1, '#F1F5F9', '#94A3B8', 1, 0.02)
        ax.text(x + 0.2, y + 0.75, title, ha='left', va='center', color=C_DARK_BLUE, fontsize=9.5, fontweight='bold')
        ax.text(x + 0.2, y + 0.35, desc, ha='left', va='center', color=C_TEXT_MUTED, fontsize=8.5)

    plt.tight_layout()
    path = os.path.join('diagrams', '00_complete_architecture_workflow.png')
    plt.savefig(path, bbox_inches='tight', dpi=220)
    plt.close()

# ==============================================================================
# DIAGRAM 1: MODULE 1
# ==============================================================================
def generate_module1_diagram():
    fig, ax = plt.subplots(figsize=(14, 8), dpi=220)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis('off')
    fig.patch.set_facecolor('#F8FAFC')

    create_rounded_box(ax, 0.5, 7.1, 13.0, 0.7, '#991B1B', '#7F1D1D', 1.5, 0.04)
    ax.text(7.0, 7.45, "Module 1 Workflow: Digital Media Upload, Metadata Extraction & Dual-Vault Generator", 
            ha='center', va='center', color='white', fontsize=12.5, fontweight='bold')

    boxes = [
        ("1. Media Ingestion", "Upload JPEG/PNG\nBinary stream read\nCheck image headers", 0.6, 4.5, 2.6, '#FEE2E2', '#DC2626'),
        ("2. Binary EXIF Scan", "Parse APP1 Segment\nExtract GPS, Camera,\nTimestamp & Serial", 3.6, 4.5, 2.6, '#FEF3C7', '#D97706'),
        ("3. GPS Decimal Calc", "DMS to Decimal:\nLat/Lon coordinates\nGeofencing detection", 6.6, 4.5, 2.6, '#DBEAFE', '#2563EB'),
        ("4. Threat Profiling", "Risk Score (0-100)\nCritical/High/Med/Low\nThreat breakdown", 9.6, 4.5, 2.6, '#FEE2E2', '#DC2626'),
    ]
    for title, desc, x, y, w, bg, border in boxes:
        create_rounded_box(ax, x, y, w, 1.8, bg, border, 1.5, 0.03)
        ax.text(x + w/2, y + 1.4, title, ha='center', va='center', color=border, fontsize=10, fontweight='bold')
        ax.text(x + w/2, y + 0.65, desc, ha='center', va='center', color=C_TEXT_MAIN, fontsize=8.5, linespacing=1.3)
        if x < 9.0:
            ax.annotate('', xy=(x + w + 0.35, y + 0.9), xytext=(x + w + 0.05, y + 0.9),
                        arrowprops=dict(arrowstyle="->", color=C_DARK_BLUE, lw=2))

    ax.annotate('', xy=(10.9, 3.8), xytext=(10.9, 4.5), arrowprops=dict(arrowstyle="->", color=C_DARK_BLUE, lw=2))
    ax.annotate('', xy=(5.0, 3.8), xytext=(10.9, 4.5), arrowprops=dict(arrowstyle="->", color=C_DARK_BLUE, lw=2))

    create_rounded_box(ax, 0.8, 1.5, 5.4, 2.1, '#D1FAE5', '#059669', 1.5, 0.03)
    ax.text(3.5, 3.2, "Branch A: Public Sanitization Stream", ha='center', va='center', color='#059669', fontsize=10.5, fontweight='bold')
    ax.text(3.5, 2.3, "• Complete EXIF/APP1 stripping\n• Sterilized raster passed to Module 2\n• Zero location or hardware exposure", 
            ha='center', va='center', color=C_TEXT_MAIN, fontsize=8.5, linespacing=1.3)

    create_rounded_box(ax, 7.8, 1.5, 5.6, 2.1, '#EDE9FE', '#7C3AED', 1.5, 0.03)
    ax.text(10.6, 3.2, "Branch B: Owner Provenance Cryptovault", ha='center', va='center', color='#7C3AED', fontsize=10.5, fontweight='bold')
    ax.text(10.6, 2.2, "• Envelope Encryption: AES-256-GCM + RSA-OAEP\n• Raw EXIF encrypted with Owner's Public Key\n• Forensic proof preserved without public leak", 
            ha='center', va='center', color=C_TEXT_MAIN, fontsize=8.5, linespacing=1.3)

    create_rounded_box(ax, 0.5, 0.3, 13.0, 0.9, '#FFFFFF', C_BORDER, 1.2, 0.02)
    ax.text(7.0, 0.75, "Cryptographic Formulation: Vault = RSA-OAEP_Pub(K_aes) || AES-GCM_K_aes(EXIF_Payload) ; Decimal = D + M/60 + S/3600", 
            ha='center', va='center', color=C_DARK_BLUE, fontsize=9.5, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '01_module1_metadata_profiler.png')
    plt.savefig(path, bbox_inches='tight', dpi=220)
    plt.close()

# ==============================================================================
# DIAGRAM 2: MODULE 2
# ==============================================================================
def generate_module2_diagram():
    fig, ax = plt.subplots(figsize=(14, 8), dpi=220)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis('off')
    fig.patch.set_facecolor('#F8FAFC')

    create_rounded_box(ax, 0.5, 7.1, 13.0, 0.7, '#065F46', '#047857', 1.5, 0.04)
    ax.text(7.0, 7.45, "Module 2 Workflow: Sensitive Metadata Removal & Classical Transposition Pre-processor", 
            ha='center', va='center', color='white', fontsize=12.5, fontweight='bold')

    steps = [
        ("Step 1: Raster Decoding", "Deconstruct JPEG to\nraw RGB pixel array\nDrop all file headers", 0.6, 4.4, 2.8, '#E0F2FE', '#0284C7'),
        ("Step 2: 2D Transposition", "Syllabus Unit 1:\nBlock Permutation\nShuffle 16x16 blocks\nBreak autocorrelation", 3.8, 4.4, 3.0, '#FEF3C7', '#D97706'),
        ("Step 3: Anti-Stego Scrub", "Bit-depth normalization\nPurge hidden LSB marks\nSterilize data chunks", 7.2, 4.4, 2.8, '#D1FAE5', '#059669'),
        ("Step 4: Clean Re-encoding", "Generate clean JPEG/PNG\nRebuild fresh headers\n0 remaining tags", 10.4, 4.4, 3.0, '#F1F5F9', '#475569'),
    ]
    for title, desc, x, y, w, bg, border in steps:
        create_rounded_box(ax, x, y, w, 2.0, bg, border, 1.5, 0.03)
        ax.text(x + w/2, y + 1.6, title, ha='center', va='center', color=border, fontsize=10, fontweight='bold')
        ax.text(x + w/2, y + 0.75, desc, ha='center', va='center', color=C_TEXT_MAIN, fontsize=8.5, linespacing=1.3)
        if x < 10.0:
            ax.annotate('', xy=(x + w + 0.35, y + 1.0), xytext=(x + w + 0.05, y + 1.0),
                        arrowprops=dict(arrowstyle="->", color=C_DARK_BLUE, lw=2))

    create_rounded_box(ax, 0.8, 1.6, 5.8, 2.3, '#FFFFFF', '#059669', 1.5, 0.03)
    ax.text(3.7, 3.45, "Perceptual Fidelity Check (pHash)", ha='center', va='center', color='#059669', fontsize=10.5, fontweight='bold')
    ax.text(3.7, 2.5, "• Compute 64-bit DCT-based Perceptual Hash\n• Hamming Distance: D_H(H_orig, H_clean) = 0\n• Proves 100% human visual clarity preserved", 
            ha='center', va='center', color=C_TEXT_MAIN, fontsize=8.5, linespacing=1.3)

    create_rounded_box(ax, 7.4, 1.6, 5.8, 2.3, '#FFFFFF', '#2563EB', 1.5, 0.03)
    ax.text(10.3, 3.45, "Cryptographic Integrity Attestation", ha='center', va='center', color='#2563EB', fontsize=10.5, fontweight='bold')
    ax.text(10.3, 2.5, "• Original SHA-256 vs Sanitized SHA-256\n• Mathematical proof of binary modification\n• Verified 0 EXIF bytes remain in output", 
            ha='center', va='center', color=C_TEXT_MAIN, fontsize=8.5, linespacing=1.3)

    create_rounded_box(ax, 0.5, 0.3, 13.0, 0.9, '#FFFFFF', C_BORDER, 1.2, 0.02)
    ax.text(7.0, 0.75, "Mathematical Formulation: pi(x, y) = Permute_Seed(Block_k) ; D_H(pHash_A, pHash_B) = sum(bit_A XOR bit_B) == 0", 
            ha='center', va='center', color=C_DARK_BLUE, fontsize=9.5, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '02_module2_sanitization_transposition.png')
    plt.savefig(path, bbox_inches='tight', dpi=220)
    plt.close()

# ==============================================================================
# DIAGRAM 3: MODULE 3
# ==============================================================================
def generate_module3_diagram():
    fig, ax = plt.subplots(figsize=(14, 8), dpi=220)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis('off')
    fig.patch.set_facecolor('#F8FAFC')

    create_rounded_box(ax, 0.5, 7.1, 13.0, 0.7, '#075985', '#0369A1', 1.5, 0.04)
    ax.text(7.0, 7.45, "Module 3 Workflow: Authenticated Media Encryption & Cryptographic Tamper Defense", 
            ha='center', va='center', color='white', fontsize=12.5, fontweight='bold')

    flow_boxes = [
        ("Sanitized Media Input", "Sterilized raster\nPayload bytes P\nReady for encryption", 0.6, 4.4, 2.6, '#F8FAFC', C_BORDER),
        ("CSPRNG Key Generation", "os.urandom(32) -> 256-bit DEK\nos.urandom(12) -> 96-bit Nonce IV\nIndependent per-file keys", 3.5, 4.4, 3.2, '#FEF3C7', '#D97706'),
        ("AES-256-GCM Core", "Counter Mode Encryption:\nC = P XOR AES_K(Counter_i)\nFast parallel stream cipher", 7.0, 4.4, 3.1, '#E0F2FE', '#0284C7'),
        ("Galois GMAC Tag", "GHASH over GF(2^128)\n128-bit Authentication Tag\nIntegrity commitment", 10.4, 4.4, 3.0, '#D1FAE5', '#059669'),
    ]
    for title, desc, x, y, w, bg, border in flow_boxes:
        create_rounded_box(ax, x, y, w, 2.0, bg, border, 1.5, 0.03)
        ax.text(x + w/2, y + 1.6, title, ha='center', va='center', color=border, fontsize=10, fontweight='bold')
        ax.text(x + w/2, y + 0.75, desc, ha='center', va='center', color=C_TEXT_MAIN, fontsize=8.5, linespacing=1.3)
        if x < 10.0:
            ax.annotate('', xy=(x + w + 0.25, y + 1.0), xytext=(x + w + 0.05, y + 1.0),
                        arrowprops=dict(arrowstyle="->", color=C_DARK_BLUE, lw=2))

    create_rounded_box(ax, 0.8, 1.6, 12.4, 2.3, '#FFFFFF', '#DC2626', 1.5, 0.03)
    ax.text(7.0, 3.45, "Galois/Counter Mode (GCM) Tamper Detection Mechanism", ha='center', va='center', color='#DC2626', fontsize=11, fontweight='bold')
    
    td_steps = [
        ("Ciphertext Modification", "Attacker flips 1 bit in storage:\nC'[i] = C[i] XOR 0x01", 1.2, 1.8, 3.4),
        ("GMAC Tag Computation", "Recipient calculates GMAC(C')\nover Galois Field GF(2^128)", 5.2, 1.8, 3.4),
        ("Tamper Rejection", "Calculated Tag != Stored Tag\nHALT Decryption; Raise InvalidTag", 9.2, 1.8, 3.6),
    ]
    for title, desc, x, y, w in td_steps:
        create_rounded_box(ax, x, y, w, 1.3, '#FEF2F2', '#EF4444', 1, 0.02)
        ax.text(x + w/2, y + 0.95, title, ha='center', va='center', color='#991B1B', fontsize=9, fontweight='bold')
        ax.text(x + w/2, y + 0.45, desc, ha='center', va='center', color=C_TEXT_MAIN, fontsize=8, linespacing=1.2)

    create_rounded_box(ax, 0.5, 0.3, 13.0, 0.9, '#FFFFFF', C_BORDER, 1.2, 0.02)
    ax.text(7.0, 0.75, "Cryptographic Formulation: C_i = P_i XOR AES_K(J_0 + i) ; Tag = GHASH_H(A || C) XOR AES_K(J_0) in GF(2^128)", 
            ha='center', va='center', color=C_DARK_BLUE, fontsize=9.5, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '03_module3_authenticated_encryption.png')
    plt.savefig(path, bbox_inches='tight', dpi=220)
    plt.close()

# ==============================================================================
# DIAGRAM 4: MODULE 4
# ==============================================================================
def generate_module4_diagram():
    fig, ax = plt.subplots(figsize=(14, 8), dpi=220)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis('off')
    fig.patch.set_facecolor('#F8FAFC')

    create_rounded_box(ax, 0.5, 7.1, 13.0, 0.7, '#92400E', '#B45309', 1.5, 0.04)
    ax.text(7.0, 7.45, "Module 4 Workflow: 2-of-2 Ephemeral Key Sharding & Cryptographic Self-Destruction", 
            ha='center', va='center', color='white', fontsize=12.5, fontweight='bold')

    create_rounded_box(ax, 0.6, 4.3, 3.2, 2.3, '#FEF3C7', '#D97706', 1.5, 0.03)
    ax.text(2.2, 6.1, "1. 256-bit DEK Generation", ha='center', va='center', color='#D97706', fontsize=10, fontweight='bold')
    ax.text(2.2, 5.1, "• DEK from Module 3\n• Split via 2-of-2 XOR:\n  Shard A = os.urandom(32)\n  Shard B = DEK XOR Shard A", 
            ha='center', va='center', color=C_TEXT_MAIN, fontsize=8.5, linespacing=1.3)

    create_rounded_box(ax, 4.4, 5.3, 4.2, 1.4, '#E0F2FE', '#0284C7', 1.5, 0.03)
    ax.text(6.5, 6.3, "Shard A (Client URL Fragment)", ha='center', va='center', color='#0284C7', fontsize=9.5, fontweight='bold')
    ax.text(6.5, 5.7, "Placed in URL hash: /view/<id>#key=ShardA\nServer never logs URL anchor in HTTP history", ha='center', va='center', color=C_TEXT_MAIN, fontsize=8)

    create_rounded_box(ax, 4.4, 3.7, 4.2, 1.4, '#FEE2E2', '#DC2626', 1.5, 0.03)
    ax.text(6.5, 4.7, "Shard B (Server Repository)", ha='center', va='center', color='#DC2626', fontsize=9.5, fontweight='bold')
    ax.text(6.5, 4.1, "Stored in SQLite with strict TTL countdown\nArmed for automated memory zeroization", ha='center', va='center', color=C_TEXT_MAIN, fontsize=8)

    create_rounded_box(ax, 9.3, 3.7, 4.1, 3.0, '#FFFFFF', '#059669', 1.5, 0.03)
    ax.text(11.35, 6.3, "2. Recipient In-Memory Recombination", ha='center', va='center', color='#059669', fontsize=10, fontweight='bold')
    ax.text(11.35, 5.4, "DEK = Shard_A XOR Shard_B\nDecrypted strictly in RAM\nStreamed to HTML5 canvas", ha='center', va='center', color=C_TEXT_MAIN, fontsize=8.5, linespacing=1.3)
    ax.text(11.35, 4.5, "3. Zeroization Self-Destruct", ha='center', va='center', color='#DC2626', fontsize=10, fontweight='bold')
    ax.text(11.35, 4.0, "TTL expires / Burn-on-Read triggers:\nShard B overwritten with 0x00", ha='center', va='center', color=C_TEXT_MAIN, fontsize=8)

    ax.annotate('', xy=(4.3, 6.0), xytext=(3.8, 5.5), arrowprops=dict(arrowstyle="->", color=C_DARK_BLUE, lw=2))
    ax.annotate('', xy=(4.3, 4.4), xytext=(3.8, 5.0), arrowprops=dict(arrowstyle="->", color=C_DARK_BLUE, lw=2))
    ax.annotate('', xy=(9.2, 5.6), xytext=(8.6, 5.8), arrowprops=dict(arrowstyle="->", color=C_DARK_BLUE, lw=2))
    ax.annotate('', xy=(9.2, 4.6), xytext=(8.6, 4.4), arrowprops=dict(arrowstyle="->", color=C_DARK_BLUE, lw=2))

    create_rounded_box(ax, 0.6, 1.5, 12.8, 1.8, '#F8FAFC', '#475569', 1.5, 0.03)
    ax.text(7.0, 2.9, "Claude Shannon's Information-Theoretic Perfect Secrecy Guarantee", ha='center', va='center', color=C_DARK_BLUE, fontsize=10.5, fontweight='bold')
    ax.text(7.0, 2.1, "When Shard B is zeroized, the uncertainty of DEK given Shard A is identical to uniform distribution over 2^256 keys.\nPossession of Shard A + Ciphertext leaves exactly 256 bits of entropy. Brute force requires 1.15 x 10^77 computations (Mathematically Impossible).", 
            ha='center', va='center', color=C_TEXT_MUTED, fontsize=8.5, linespacing=1.3)

    create_rounded_box(ax, 0.5, 0.3, 13.0, 0.9, '#FFFFFF', C_BORDER, 1.2, 0.02)
    ax.text(7.0, 0.75, "Mathematical Formulation: S_1 = R in {0,1}^256 ; S_2 = DEK XOR S_1 ; H(DEK | S_1) = H(DEK) = 256 bits", 
            ha='center', va='center', color=C_DARK_BLUE, fontsize=9.5, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '04_module4_ephemeral_split_key.png')
    plt.savefig(path, bbox_inches='tight', dpi=220)
    plt.close()

# ==============================================================================
# DIAGRAM 5: MODULE 5
# ==============================================================================
def generate_module5_diagram():
    fig, ax = plt.subplots(figsize=(14, 8), dpi=220)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis('off')
    fig.patch.set_facecolor('#F8FAFC')

    create_rounded_box(ax, 0.5, 7.1, 13.0, 0.7, '#5B21B6', '#6D28D9', 1.5, 0.04)
    ax.text(7.0, 7.45, "Module 5 Workflow: Tamper-Evident SHA-256 Hash-Chain Audit Ledger & Dashboard", 
            ha='center', va='center', color='white', fontsize=12.5, fontweight='bold')

    blocks = [
        ("Genesis Block #0", "Prev: 0000...0000\nEvent: LEDGER_INIT\nHash: e7c22ffe18...", 0.6, 4.3, 2.8, '#F1F5F9', '#64748B'),
        ("Audit Block #1", "Prev: e7c22ffe18...\nEvent: METADATA_EXTRACT\nHash: 84a9f3b17c...", 3.8, 4.3, 2.9, '#EDE9FE', '#7C3AED'),
        ("Audit Block #2", "Prev: 84a9f3b17c...\nEvent: AES_ENCRYPTED\nHash: 51bc29fa41...", 7.1, 4.3, 2.9, '#EDE9FE', '#7C3AED'),
        ("Audit Block #3", "Prev: 51bc29fa41...\nEvent: KEY_SHREDDED\nHash: 9f03b211dc...", 10.4, 4.3, 3.0, '#EDE9FE', '#7C3AED'),
    ]
    for title, desc, x, y, w, bg, border in blocks:
        create_rounded_box(ax, x, y, w, 2.1, bg, border, 1.5, 0.03)
        ax.text(x + w/2, y + 1.7, title, ha='center', va='center', color=border, fontsize=10, fontweight='bold')
        ax.text(x + w/2, y + 0.85, desc, ha='center', va='center', color=C_TEXT_MAIN, fontsize=8.5, linespacing=1.3, fontfamily='monospace')
        if x < 10.0:
            ax.annotate('', xy=(x + w + 0.35, y + 1.05), xytext=(x + w + 0.05, y + 1.05),
                        arrowprops=dict(arrowstyle="->", color=C_DARK_BLUE, lw=2.5))

    create_rounded_box(ax, 0.6, 1.5, 12.8, 2.4, '#FFFFFF', '#059669', 1.5, 0.03)
    ax.text(7.0, 3.55, "Full Mathematical Ledger Integrity Verification Algorithm", ha='center', va='center', color='#059669', fontsize=11, fontweight='bold')

    v_steps = [
        ("Step 1: Pointer Check", "Verify b[i].prev_hash == b[i-1].block_hash\nEnsures strict chronological pointer continuity", 1.0, 1.7, 3.6),
        ("Step 2: Hash Recomputation", "Recompute SHA-256(i || prev || event || data || T)\nVerify recomputed digest == stored block_hash", 5.0, 1.7, 4.0),
        ("Step 3: Tamper Pinpoint", "If any mismatch occurs, traversal flags:\nINTEGRITY_VIOLATION at Block #k immediately", 9.4, 1.7, 3.6),
    ]
    for title, desc, x, y, w in v_steps:
        create_rounded_box(ax, x, y, w, 1.5, '#F0FDF4', '#16A34A', 1, 0.02)
        ax.text(x + w/2, y + 1.15, title, ha='center', va='center', color='#15803D', fontsize=9.5, fontweight='bold')
        ax.text(x + w/2, y + 0.55, desc, ha='center', va='center', color=C_TEXT_MAIN, fontsize=8, linespacing=1.2)

    create_rounded_box(ax, 0.5, 0.3, 13.0, 0.9, '#FFFFFF', C_BORDER, 1.2, 0.02)
    ax.text(7.0, 0.75, "Cryptographic Formulation: H_i = SHA-256( i || H_{i-1} || Event_Type || Event_Data || Timestamp ) ; H_0 = SHA-256(Genesis)", 
            ha='center', va='center', color=C_DARK_BLUE, fontsize=9.5, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '05_module5_hash_chain_audit.png')
    plt.savefig(path, bbox_inches='tight', dpi=220)
    plt.close()

if __name__ == '__main__':
    generate_master_architecture()
    generate_module1_diagram()
    generate_module2_diagram()
    generate_module3_diagram()
    generate_module4_diagram()
    generate_module5_diagram()
    print("ALL 6 DIAGRAMS SUCCESSFULLY REGENERATED WITH CLEAN TYPOGRAPHY!")
