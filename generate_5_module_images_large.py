import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs('diagrams', exist_ok=True)
os.makedirs('static/img/diagrams', exist_ok=True)

# Colors
BG_CANVAS      = '#FFFFFF'
CARD_BG        = '#FFFFFF'
BORDER_DARK    = '#0F172A'

FILL_AMBER     = '#FEF3C7'
STROKE_AMBER   = '#D97706'
FILL_CYAN      = '#E0F2FE'
STROKE_CYAN    = '#0284C7'
FILL_GREEN     = '#D1FAE5'
STROKE_GREEN   = '#059669'
FILL_PURPLE    = '#EDE9FE'
STROKE_PURPLE  = '#7C3AED'
FILL_RED       = '#FEE2E2'
STROKE_RED     = '#DC2626'
FILL_BLUE      = '#DBEAFE'
STROKE_BLUE    = '#2563EB'
FILL_GRAY      = '#F1F5F9'

TEXT_BLACK     = '#0F172A'
TEXT_SECONDARY = '#1E293B'

def draw_card(ax, x, y, w, h, bg=CARD_BG, border=BORDER_DARK, lw=2.0, radius=0.03, shadow=True):
    if shadow:
        s_box = patches.FancyBboxPatch(
            (x + 0.08, y - 0.08), w, h,
            boxstyle=f"round,pad=0,rounding_size={radius}",
            facecolor='#CBD5E1', edgecolor='none', zorder=1
        )
        ax.add_patch(s_box)
    card = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=bg, edgecolor=border, linewidth=lw, zorder=2
    )
    ax.add_patch(card)
    return card

def draw_pill(ax, x, y, text, bg=FILL_AMBER, border=BORDER_DARK, text_color=TEXT_BLACK, fs=14):
    w = len(text) * 0.13 + 0.65
    h = 0.58
    pill = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size=0.25",
        facecolor=bg, edgecolor=border, linewidth=1.8, zorder=4
    )
    ax.add_patch(pill)
    ax.text(x + w/2, y + h/2, text, ha='center', va='center', color=text_color,
            fontsize=fs, fontweight='bold', zorder=5)
    return w

def draw_icon(ax, cx, cy, icon_type='shield', size=0.44, fill_color=FILL_AMBER, border_color=BORDER_DARK):
    circle = patches.Circle((cx, cy), size, facecolor=fill_color, edgecolor=border_color, linewidth=2.2, zorder=3)
    ax.add_patch(circle)
    r = size * 0.58
    c_line = BORDER_DARK

    if icon_type == 'shield':
        pts = [[cx - r, cy + r*0.6], [cx + r, cy + r*0.6], [cx + r*0.8, cy - r*0.2], [cx, cy - r], [cx - r*0.8, cy - r*0.2]]
        ax.add_patch(patches.Polygon(pts, closed=True, facecolor=c_line, zorder=4))
        ax.add_patch(patches.Circle((cx, cy + r*0.1), r*0.26, facecolor=fill_color, zorder=5))
    elif icon_type == 'lock':
        ax.add_patch(patches.Rectangle((cx - r*0.65, cy - r*0.65), r*1.3, r*0.95, facecolor=c_line, zorder=4))
        ax.add_patch(patches.Arc((cx, cy + r*0.3), r*0.85, r*1.0, angle=0, theta1=0, theta2=180, color=c_line, lw=3.0, zorder=4))
        ax.add_patch(patches.Circle((cx, cy - r*0.15), r*0.2, facecolor=fill_color, zorder=5))
    elif icon_type == 'key':
        ax.add_patch(patches.Circle((cx - r*0.35, cy), r*0.45, facecolor='none', edgecolor=c_line, lw=2.8, zorder=4))
        ax.plot([cx + r*0.1, cx + r*0.95], [cy, cy], color=c_line, lw=3.0, zorder=4)
        ax.plot([cx + r*0.65, cx + r*0.65], [cy, cy - r*0.4], color=c_line, lw=2.8, zorder=4)
        ax.plot([cx + r*0.9, cx + r*0.9], [cy, cy - r*0.4], color=c_line, lw=2.8, zorder=4)
    elif icon_type == 'radar':
        ax.add_patch(patches.Circle((cx, cy), r*0.85, facecolor='none', edgecolor=c_line, lw=2.0, zorder=4))
        ax.add_patch(patches.Circle((cx, cy), r*0.45, facecolor='none', edgecolor=c_line, lw=2.0, zorder=4))
        ax.plot([cx - r, cx + r], [cy, cy], color=c_line, lw=2.0, zorder=4)
        ax.plot([cx, cx], [cy - r, cy + r], color=c_line, lw=2.0, zorder=4)
        ax.add_patch(patches.Circle((cx + r*0.35, cy + r*0.35), r*0.2, facecolor='#DC2626', zorder=5))
    elif icon_type == 'chip':
        ax.add_patch(patches.Rectangle((cx - r*0.65, cy - r*0.65), r*1.3, r*1.3, facecolor=c_line, zorder=4))
        ax.add_patch(patches.Rectangle((cx - r*0.38, cy - r*0.38), r*0.76, r*0.76, facecolor=fill_color, zorder=5))
        for off in [-r*0.38, 0, r*0.38]:
            ax.plot([cx + off, cx + off], [cy + r*0.65, cy + r*1.05], color=c_line, lw=2.2, zorder=3)
            ax.plot([cx + off, cx + off], [cy - r*0.65, cy - r*1.05], color=c_line, lw=2.2, zorder=3)
            ax.plot([cx + r*0.65, cx + r*1.05], [cy + off, cy + off], color=c_line, lw=2.2, zorder=3)
            ax.plot([cx - r*0.65, cx - r*1.05], [cy + off, cy + off], color=c_line, lw=2.2, zorder=3)
    elif icon_type == 'chain':
        ax.add_patch(patches.Ellipse((cx - r*0.35, cy), r*1.0, r*0.55, angle=35, facecolor='none', edgecolor=c_line, lw=3.0, zorder=4))
        ax.add_patch(patches.Ellipse((cx + r*0.35, cy), r*1.0, r*0.55, angle=35, facecolor='none', edgecolor=c_line, lw=3.0, zorder=4))
    elif icon_type == 'fire':
        pts = [[cx, cy + r*0.95], [cx + r*0.65, cy + r*0.25], [cx + r*0.75, cy - r*0.65], [cx + r*0.35, cy - r*0.95],
               [cx, cy - r*0.45], [cx - r*0.35, cy - r*0.95], [cx - r*0.75, cy - r*0.65], [cx - r*0.65, cy + r*0.25]]
        ax.add_patch(patches.Polygon(pts, closed=True, facecolor=c_line, zorder=4))
        ax.add_patch(patches.Circle((cx, cy - r*0.3), r*0.3, facecolor='#DC2626', zorder=5))
    elif icon_type == 'database':
        for dy in [r*0.45, 0, -r*0.45]:
            ax.add_patch(patches.Ellipse((cx, cy + dy), r*1.4, r*0.48, facecolor=c_line, edgecolor=fill_color, lw=1.8, zorder=4))
    elif icon_type == 'clock':
        ax.add_patch(patches.Circle((cx, cy), r*0.88, facecolor='none', edgecolor=c_line, lw=2.8, zorder=4))
        ax.plot([cx, cx], [cy, cy + r*0.55], color=c_line, lw=3.0, zorder=5)
        ax.plot([cx, cx + r*0.45], [cy, cy], color=c_line, lw=2.8, zorder=5)
    elif icon_type == 'check':
        ax.add_patch(patches.Circle((cx, cy), r*0.85, facecolor=c_line, zorder=4))
        ax.plot([cx - r*0.42, cx - r*0.1, cx + r*0.5], [cy, cy - r*0.35, cy + r*0.4],
                color=fill_color, lw=3.5, solid_capstyle='round', zorder=5)

# ==============================================================================
# MODULE 1 (LARGE 16-20pt TEXT)
# ==============================================================================
def draw_module1():
    fig, ax = plt.subplots(figsize=(18.0, 12.0), dpi=200)
    ax.set_xlim(0, 18.0)
    ax.set_ylim(0, 12.0)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    # Header
    draw_card(ax, 0.6, 10.5, 16.8, 1.2, bg='#991B1B', border=BORDER_DARK, lw=2.5, radius=0.03, shadow=True)
    draw_icon(ax, 1.3, 11.1, icon_type='radar', size=0.45, fill_color=FILL_RED, border_color='#FFFFFF')
    ax.text(2.0, 11.25, "MODULE 1: Metadata Profiler, Threat Engine & Dual-Vault Generator", 
            va='center', color='#FFFFFF', fontsize=20, fontweight='bold')
    ax.text(2.0, 10.8, "Binary EXIF Ingestion | GPS Rational Conversion | Threat Scoring | Asymmetric RSA-OAEP Vault", 
            va='center', color='#FECACA', fontsize=14.5)
    draw_pill(ax, 13.6, 10.82, "UNIT 2: RSA-OAEP", bg='#FEE2E2', border='#FFFFFF', text_color='#991B1B', fs=13.5)

    # 4 Upper Cards
    steps = [
        ("1. Media Ingestion", "• Ingest JPEG/PNG bytes\n• Read binary headers\n• Detect image magic tags\n• Stream to memory", 'chip', 0.6, 5.8, 3.9, FILL_BLUE),
        ("2. Binary EXIF Scan", "• Parse APP1 (0xFFE1)\n• Extract GPS coordinates\n• Camera model & timestamp\n• Lens serial numbers", 'radar', 4.9, 5.8, 3.9, FILL_RED),
        ("3. GPS Decimal Calc", "• Convert DMS to Decimal\n• D + M/60 + S/3600\n• High-precision geospatial\n• Exact risk localization", 'clock', 9.2, 5.8, 3.9, FILL_CYAN),
        ("4. Threat Profiling", "• Privacy Score (0-100)\n• Risk: Critical/High/Low\n• Vulnerability tag analysis\n• Dual-stream dispatch", 'fire', 13.5, 5.8, 3.9, FILL_AMBER),
    ]
    for title, desc, itype, x, y, w, fcol in steps:
        draw_card(ax, x, y, w, 4.3, bg='#FFFFFF', border=BORDER_DARK, lw=2.0, radius=0.03, shadow=True)
        draw_icon(ax, x + 0.65, y + 3.6, icon_type=itype, size=0.38, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 1.25, y + 3.62, title, ha='left', va='center', color=BORDER_DARK, fontsize=18.5, fontweight='bold')
        ax.plot([x + 0.25, x + w - 0.25], [y + 3.05, y + 3.05], color='#E2E8F0', lw=1.5)
        ax.text(x + 0.3, y + 1.5, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=16.5, linespacing=1.45)
        if x < 13.0:
            ax.annotate('', xy=(x + w + 0.32, y + 2.1), xytext=(x + w + 0.05, y + 2.1),
                        arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=3.0))

    # Lower 2 Cards
    draw_card(ax, 0.6, 1.7, 8.2, 3.7, bg='#F0FDF4', border=BORDER_DARK, lw=2.2, radius=0.03, shadow=True)
    draw_icon(ax, 1.35, 4.75, icon_type='check', size=0.40, fill_color=FILL_GREEN, border_color=BORDER_DARK)
    ax.text(1.95, 4.75, "Branch A: Public Sanitization Stream", va='center', color=STROKE_GREEN, fontsize=19, fontweight='bold')
    ax.text(1.0, 3.0, "• Complete EXIF/APP1 stripping (Zero residual tags)\n• Sterilized raster forwarded directly to Module 2\n• Zero physical location or camera serial exposure\n• 100% safe public transmission and distribution", 
            ha='left', va='center', color=TEXT_SECONDARY, fontsize=16.0, linespacing=1.45)

    draw_card(ax, 9.2, 1.7, 8.2, 3.7, bg='#FAF5FF', border=BORDER_DARK, lw=2.2, radius=0.03, shadow=True)
    draw_icon(ax, 9.95, 4.75, icon_type='shield', size=0.40, fill_color=FILL_PURPLE, border_color=BORDER_DARK)
    ax.text(10.55, 4.75, "Branch B: Owner Provenance Cryptovault", va='center', color=STROKE_PURPLE, fontsize=19, fontweight='bold')
    ax.text(9.6, 3.0, "• Hybrid Envelope: AES-256-GCM + RSA-OAEP-2048\n• Raw EXIF encrypted under Owner's Public Key (n, e)\n• Full legal proof & forensic provenance preserved\n• Owner proves copyright without public privacy leaks", 
            ha='left', va='center', color=TEXT_SECONDARY, fontsize=16.0, linespacing=1.45)

    # Bottom Formula
    draw_card(ax, 0.6, 0.3, 16.8, 1.05, bg='#F8FAFC', border=BORDER_DARK, lw=1.8, radius=0.02, shadow=False)
    ax.text(9.0, 0.9, "Cryptographic Formulation: Vault = RSA-OAEP_Pub(K_aes) || AES-GCM_K_aes(EXIF)", 
            ha='center', va='center', color=BORDER_DARK, fontsize=16.5, fontweight='bold', fontfamily='monospace')
    ax.text(9.0, 0.55, "GPS Decimal Conversion: Lat_Dec = Degrees + (Minutes / 60) + (Seconds / 3600)", 
            ha='center', va='center', color='#991B1B', fontsize=16.5, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '01_module1_metadata_profiler_white.png')
    plt.savefig(path, bbox_inches='tight', dpi=200)
    plt.close()
    print(f"Generated {path} with massive 16-20pt text")

# ==============================================================================
# MODULE 2 (LARGE 16-20pt TEXT)
# ==============================================================================
def draw_module2():
    fig, ax = plt.subplots(figsize=(18.0, 12.0), dpi=200)
    ax.set_xlim(0, 18.0)
    ax.set_ylim(0, 12.0)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    # Header
    draw_card(ax, 0.6, 10.5, 16.8, 1.2, bg='#065F46', border=BORDER_DARK, lw=2.5, radius=0.03, shadow=True)
    draw_icon(ax, 1.3, 11.1, icon_type='shield', size=0.45, fill_color=FILL_GREEN, border_color='#FFFFFF')
    ax.text(2.0, 11.25, "MODULE 2: Sensitive Metadata Removal & Classical Transposition", 
            va='center', color='#FFFFFF', fontsize=20, fontweight='bold')
    ax.text(2.0, 10.8, "Raster Deconstruction | 2D Spatial Block Permutation | Anti-Steganography | pHash Attestation", 
            va='center', color='#A7F3D0', fontsize=14.5)
    draw_pill(ax, 13.3, 10.82, "UNIT 1: TRANSPOSITION", bg='#D1FAE5', border='#FFFFFF', text_color='#065F46', fs=13.5)

    # 4 Upper Cards
    steps = [
        ("1. Raster Decoding", "• Deconstruct JPEG/PNG\n• Raw RGB pixel matrix\n• Drop all binary markers\n• Zero header metadata", 'chip', 0.6, 5.8, 3.9, FILL_BLUE),
        ("2. 2D Transposition", "• Unit 1: Permutation\n• Keyed Block Shuffle\n• 16x16 macro-blocks\n• Break spatial correlation", 'key', 4.9, 5.8, 3.9, FILL_AMBER),
        ("3. Anti-Stego Scrub", "• Bit-depth normalization\n• Purge hidden LSB tags\n• Strip covert channels\n• Data chunk sterilization", 'radar', 9.2, 5.8, 3.9, FILL_RED),
        ("4. Clean Re-encode", "• Fresh sanitized raster\n• Rebuilt clean markers\n• 0 remaining tags verified\n• Ready for modern cipher", 'check', 13.5, 5.8, 3.9, FILL_GREEN),
    ]
    for title, desc, itype, x, y, w, fcol in steps:
        draw_card(ax, x, y, w, 4.3, bg='#FFFFFF', border=BORDER_DARK, lw=2.0, radius=0.03, shadow=True)
        draw_icon(ax, x + 0.65, y + 3.6, icon_type=itype, size=0.38, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 1.25, y + 3.62, title, ha='left', va='center', color=BORDER_DARK, fontsize=18.5, fontweight='bold')
        ax.plot([x + 0.25, x + w - 0.25], [y + 3.05, y + 3.05], color='#E2E8F0', lw=1.5)
        ax.text(x + 0.3, y + 1.5, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=16.5, linespacing=1.45)
        if x < 13.0:
            ax.annotate('', xy=(x + w + 0.32, y + 2.1), xytext=(x + w + 0.05, y + 2.1),
                        arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=3.0))

    # Lower 2 Cards
    draw_card(ax, 0.6, 1.7, 8.2, 3.7, bg='#F0FDFA', border=BORDER_DARK, lw=2.2, radius=0.03, shadow=True)
    draw_icon(ax, 1.35, 4.75, icon_type='radar', size=0.40, fill_color=FILL_CYAN, border_color=BORDER_DARK)
    ax.text(1.95, 4.75, "Perceptual Fidelity Check (pHash)", va='center', color=STROKE_CYAN, fontsize=19, fontweight='bold')
    ax.text(1.0, 3.0, "• 64-bit Discrete Cosine Transform (DCT) Perceptual Hash\n• Hamming Distance: D_H(pHash_orig, pHash_clean) = 0\n• Mathematically verifies 100% human visual quality\n• Zero compression artifacts or visible distortions", 
            ha='left', va='center', color=TEXT_SECONDARY, fontsize=16.0, linespacing=1.45)

    draw_card(ax, 9.2, 1.7, 8.2, 3.7, bg='#FFFBEB', border=BORDER_DARK, lw=2.2, radius=0.03, shadow=True)
    draw_icon(ax, 9.95, 4.75, icon_type='check', size=0.40, fill_color=FILL_AMBER, border_color=BORDER_DARK)
    ax.text(10.55, 4.75, "Cryptographic Integrity Attestation", va='center', color=STROKE_AMBER, fontsize=19, fontweight='bold')
    ax.text(9.6, 3.0, "• SHA-256 before sanitization vs SHA-256 after sanitization\n• Cryptographic proof of physical binary alteration\n• Verification check: Exactly 0 EXIF bytes remain in asset\n• Binary Hash Mismatch proves complete obliteration", 
            ha='left', va='center', color=TEXT_SECONDARY, fontsize=16.0, linespacing=1.45)

    # Bottom Formula
    draw_card(ax, 0.6, 0.3, 16.8, 1.05, bg='#F8FAFC', border=BORDER_DARK, lw=1.8, radius=0.02, shadow=False)
    ax.text(9.0, 0.9, "Classical Formulation: pi(x, y) = Keyed_Permutation_Seed(B_k)", 
            ha='center', va='center', color=BORDER_DARK, fontsize=16.5, fontweight='bold', fontfamily='monospace')
    ax.text(9.0, 0.55, "Perceptual Attestation: D_H(pHash_orig, pHash_clean) = sum(bit_A XOR bit_B) == 0", 
            ha='center', va='center', color='#065F46', fontsize=16.5, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '02_module2_sanitization_transposition_white.png')
    plt.savefig(path, bbox_inches='tight', dpi=200)
    plt.close()
    print(f"Generated {path} with massive 16-20pt text")

# ==============================================================================
# MODULE 3 (LARGE 16-20pt TEXT)
# ==============================================================================
def draw_module3():
    fig, ax = plt.subplots(figsize=(18.0, 12.0), dpi=200)
    ax.set_xlim(0, 18.0)
    ax.set_ylim(0, 12.0)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    # Header
    draw_card(ax, 0.6, 10.5, 16.8, 1.2, bg='#1E3A8A', border=BORDER_DARK, lw=2.5, radius=0.03, shadow=True)
    draw_icon(ax, 1.3, 11.1, icon_type='lock', size=0.45, fill_color=FILL_BLUE, border_color='#FFFFFF')
    ax.text(2.0, 11.25, "MODULE 3: Authenticated Media Encryption & Cryptographic Tamper Defense", 
            va='center', color='#FFFFFF', fontsize=20, fontweight='bold')
    ax.text(2.0, 10.8, "AES-256-GCM AEAD | 96-bit Nonce | Counter Diffusion | Galois Field GF(2^128) Tag", 
            va='center', color='#BFDBFE', fontsize=14.5)
    draw_pill(ax, 13.5, 10.82, "UNIT 2: AES-256-GCM", bg='#DBEAFE', border='#FFFFFF', text_color='#1E3A8A', fs=13.5)

    # 4 Upper Cards
    flow = [
        ("Sanitized Raster", "• Clean raster bytes P\n• Transposition completed\n• Input from Module 2\n• High entropy matrix", 'chip', 0.6, 5.8, 3.9, FILL_GREEN),
        ("CSPRNG Minting", "• 256-bit DEK key generation\n• 96-bit Nonce / IV vector\n• os.urandom(32) entropy\n• Non-repeating nonce rule", 'key', 4.9, 5.8, 3.9, FILL_AMBER),
        ("AES-GCM Core", "• Counter Mode Stream:\n  C_i = P_i ⊕ AES_K(CTR_i)\n• Parallel block diffusion\n• High throughput cipher", 'lock', 9.2, 5.8, 3.9, FILL_BLUE),
        ("Galois GMAC Tag", "• GHASH over field GF(2^128)\n• 128-bit Authentication Tag\n• Cryptographic integrity tag\n• Single-pass AEAD defense", 'shield', 13.5, 5.8, 3.9, FILL_PURPLE),
    ]
    for title, desc, itype, x, y, w, fcol in flow:
        draw_card(ax, x, y, w, 4.3, bg='#FFFFFF', border=BORDER_DARK, lw=2.0, radius=0.03, shadow=True)
        draw_icon(ax, x + 0.65, y + 3.6, icon_type=itype, size=0.38, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 1.25, y + 3.62, title, ha='left', va='center', color=BORDER_DARK, fontsize=18.5, fontweight='bold')
        ax.plot([x + 0.25, x + w - 0.25], [y + 3.05, y + 3.05], color='#E2E8F0', lw=1.5)
        ax.text(x + 0.3, y + 1.5, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=16.5, linespacing=1.45)
        if x < 13.0:
            ax.annotate('', xy=(x + w + 0.32, y + 2.1), xytext=(x + w + 0.05, y + 2.1),
                        arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=3.0))

    # Lower Section: Tamper Defense
    draw_card(ax, 0.6, 1.7, 16.8, 3.7, bg='#FEF2F2', border=BORDER_DARK, lw=2.2, radius=0.03, shadow=True)
    draw_icon(ax, 1.35, 4.75, icon_type='fire', size=0.40, fill_color=FILL_RED, border_color=BORDER_DARK)
    ax.text(1.95, 4.75, "Galois/Counter Mode (GCM) Tamper Detection Mechanism", va='center', color='#991B1B', fontsize=19, fontweight='bold')

    td_cards = [
        ("1. Ciphertext Mutation", "• Attacker flips 1 bit in storage:\n  C'[i] = C[i] ⊕ 0x01\n• Simulates physical tamper\n• Single bit-flip corruption", 'fire', 0.9, 1.9, 5.0, FILL_RED),
        ("2. GMAC Tag Recompute", "• Recipient evaluates GHASH over\n  finite Galois Field GF(2^128)\n• Recomputes expected tag T'\n• Detects polynomial divergence", 'chip', 6.5, 1.9, 5.0, FILL_AMBER),
        ("3. Tamper Rejection", "• Tag' ≠ Tag: HALT Decryption\n• Raise InvalidTag Exception\n• Zero plaintext is leaked\n• Tamper proof mathematically", 'shield', 12.1, 1.9, 5.0, FILL_GREEN),
    ]
    for title, desc, itype, x, y, w, fcol in td_cards:
        draw_card(ax, x, y, w, 2.4, bg='#FFFFFF', border=BORDER_DARK, lw=1.6, radius=0.02, shadow=False)
        draw_icon(ax, x + 0.55, y + 1.85, icon_type=itype, size=0.32, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 1.05, y + 1.88, title, ha='left', va='center', color=BORDER_DARK, fontsize=17, fontweight='bold')
        ax.text(x + 0.25, y + 0.75, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=15.5, linespacing=1.35)

    # Bottom Formula
    draw_card(ax, 0.6, 0.3, 16.8, 1.05, bg='#F8FAFC', border=BORDER_DARK, lw=1.8, radius=0.02, shadow=False)
    ax.text(9.0, 0.9, "CTR Stream Cipher: C_i = P_i XOR AES_K(J_0 + i)", 
            ha='center', va='center', color=BORDER_DARK, fontsize=16.5, fontweight='bold', fontfamily='monospace')
    ax.text(9.0, 0.55, "Galois Auth Tag: Tag = GHASH_H(AAD || C) XOR AES_K(J_0) in GF(2^128)", 
            ha='center', va='center', color='#1E3A8A', fontsize=16.5, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '03_module3_authenticated_encryption_white.png')
    plt.savefig(path, bbox_inches='tight', dpi=200)
    plt.close()
    print(f"Generated {path} with massive 16-20pt text")

# ==============================================================================
# MODULE 4 (LARGE 16-20pt TEXT)
# ==============================================================================
def draw_module4():
    fig, ax = plt.subplots(figsize=(18.0, 12.0), dpi=200)
    ax.set_xlim(0, 18.0)
    ax.set_ylim(0, 12.0)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    # Header
    draw_card(ax, 0.6, 10.5, 16.8, 1.2, bg='#B45309', border=BORDER_DARK, lw=2.5, radius=0.03, shadow=True)
    draw_icon(ax, 1.3, 11.1, icon_type='key', size=0.45, fill_color=FILL_AMBER, border_color='#FFFFFF')
    ax.text(2.0, 11.25, "MODULE 4: 2-of-2 Ephemeral Key Sharding & Cryptographic Self-Destruction", 
            va='center', color='#FFFFFF', fontsize=20, fontweight='bold')
    ax.text(2.0, 10.8, "Information-Theoretic Key Splitting | URL Hash Isolation | In-Memory RAM Stream | Memory Zeroization", 
            va='center', color='#FDE68A', fontsize=14.5)
    draw_pill(ax, 13.2, 10.82, "UNIT 2 & 4: SHARDING", bg='#FEF3C7', border='#FFFFFF', text_color='#B45309', fs=13.5)

    # Upper Cards: Shard Flow
    # 1. DEK Minting
    draw_card(ax, 0.6, 5.6, 4.4, 4.5, bg='#FFFFFF', border=BORDER_DARK, lw=2.0, radius=0.03, shadow=True)
    draw_icon(ax, 1.3, 9.4, icon_type='chip', size=0.40, fill_color=FILL_BLUE, border_color=BORDER_DARK)
    ax.text(1.95, 9.42, "1. 256-bit DEK Minting", va='center', color=BORDER_DARK, fontsize=18.5, fontweight='bold')
    ax.plot([0.85, 4.75], [8.85, 8.85], color='#E2E8F0', lw=1.5)
    ax.text(0.9, 7.1, "• 256-bit DEK from Module 3 (AES-GCM)\n• Split via 2-of-2 bitwise XOR:\n  Shard A = CSPRNG(256 bits)\n  Shard B = DEK ⊕ Shard A\n• Information-Theoretic Security\n• Both shards required for decrypt", 
            ha='left', va='center', color=TEXT_SECONDARY, fontsize=16.0, linespacing=1.45)

    # Shard A & Shard B
    draw_card(ax, 5.4, 8.0, 5.6, 2.1, bg='#F0FDFA', border=BORDER_DARK, lw=1.8, radius=0.02, shadow=False)
    draw_icon(ax, 6.0, 9.35, icon_type='key', size=0.34, fill_color=FILL_CYAN, border_color=BORDER_DARK)
    ax.text(6.55, 9.38, "Shard A (Client URL Fragment)", va='center', color=STROKE_CYAN, fontsize=17.5, fontweight='bold')
    ax.text(5.75, 8.55, "• Placed in URL anchor: `/view/<id>#key=ShardA`\n• RFC 3986: Web server NEVER sees URL fragment\n• Server operates in zero-knowledge state", ha='left', va='center', color=TEXT_SECONDARY, fontsize=15.0, linespacing=1.35)

    draw_card(ax, 5.4, 5.6, 5.6, 2.1, bg='#FEF2F2', border=BORDER_DARK, lw=1.8, radius=0.02, shadow=False)
    draw_icon(ax, 6.0, 6.95, icon_type='clock', size=0.34, fill_color=FILL_RED, border_color=BORDER_DARK)
    ax.text(6.55, 6.98, "Shard B (Server Repository)", va='center', color=STROKE_RED, fontsize=17.5, fontweight='bold')
    ax.text(5.75, 6.15, "• Stored in SQLite with strict TTL countdown\n• Armed for automated memory zeroization\n• Wiped with 0x00 null bytes on expiry/read", ha='left', va='center', color=TEXT_SECONDARY, fontsize=15.0, linespacing=1.35)

    # Recombination & Self-Destruct
    draw_card(ax, 11.4, 5.6, 6.0, 4.5, bg='#FFFFFF', border=BORDER_DARK, lw=2.0, radius=0.03, shadow=True)
    draw_icon(ax, 12.1, 9.4, icon_type='check', size=0.38, fill_color=FILL_GREEN, border_color=BORDER_DARK)
    ax.text(12.7, 9.42, "2. RAM Recombination", va='center', color=STROKE_GREEN, fontsize=18.5, fontweight='bold')
    ax.text(11.75, 8.4, "• DEK = Shard_A ⊕ Shard_B in browser\n• Decrypted strictly in volatile RAM\n• Streamed to HTML5 canvas blob\n• Zero plaintext bytes written to disk", ha='left', va='center', color=TEXT_SECONDARY, fontsize=15.5, linespacing=1.35)
    
    draw_icon(ax, 12.1, 6.85, icon_type='fire', size=0.38, fill_color=FILL_RED, border_color=BORDER_DARK)
    ax.text(12.7, 6.88, "3. Zeroization Self-Destruct", va='center', color='#991B1B', fontsize=18.5, fontweight='bold')
    ax.text(11.75, 6.0, "• TTL expires / Burn-on-Read triggers:\n• Shard B overwritten with 0x00 null bytes\n• Permanent cryptographic destruction", ha='left', va='center', color=TEXT_SECONDARY, fontsize=15.5, linespacing=1.35)

    # Connecting arrows
    ax.annotate('', xy=(5.3, 9.1), xytext=(5.05, 8.4), arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.8))
    ax.annotate('', xy=(5.3, 6.7), xytext=(5.05, 7.4), arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.8))
    ax.annotate('', xy=(11.3, 8.8), xytext=(11.05, 9.1), arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.8))
    ax.annotate('', xy=(11.3, 6.9), xytext=(11.05, 6.7), arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.8))

    # Lower: Shannon Entropy Box
    draw_card(ax, 0.6, 1.7, 16.8, 3.5, bg='#F8FAFC', border=BORDER_DARK, lw=2.2, radius=0.03, shadow=True)
    draw_icon(ax, 1.35, 4.65, icon_type='lock', size=0.40, fill_color=FILL_AMBER, border_color=BORDER_DARK)
    ax.text(1.95, 4.65, "Claude Shannon's Information-Theoretic Perfect Secrecy Guarantee", va='center', color=BORDER_DARK, fontsize=19, fontweight='bold')
    ax.text(1.0, 3.1, "• When Shard B is zeroized, the uncertainty of DEK given Shard A is identical to uniform distribution over 2^256 keys.\n• Possession of Shard A + Ciphertext leaves exactly 256 bits of unknown entropy in the keyspace.\n• Brute force complexity requires 1.1579 x 10^77 computations (Mathematically Impossible for any adversary).\n• Guarantees Perfect Forward Secrecy: Compromising the server or token later yields zero plaintext information.", 
            ha='left', va='center', color=TEXT_SECONDARY, fontsize=16.0, linespacing=1.45)

    # Bottom Formula
    draw_card(ax, 0.6, 0.3, 16.8, 1.05, bg='#F8FAFC', border=BORDER_DARK, lw=1.8, radius=0.02, shadow=False)
    ax.text(9.0, 0.9, "2-of-2 Secret Sharding: S_1 = CSPRNG(256) ; S_2 = DEK XOR S_1 ; DEK = S_1 XOR S_2", 
            ha='center', va='center', color=BORDER_DARK, fontsize=16.5, fontweight='bold', fontfamily='monospace')
    ax.text(9.0, 0.55, "Shannon Perfect Secrecy: H(DEK | S_1, S_2=0x00) = H(DEK) = 256 bits (Entropy Wall)", 
            ha='center', va='center', color='#B45309', fontsize=16.5, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '04_module4_ephemeral_split_key_white.png')
    plt.savefig(path, bbox_inches='tight', dpi=200)
    plt.close()
    print(f"Generated {path} with massive 16-20pt text")

# ==============================================================================
# MODULE 5 (LARGE 16-20pt TEXT)
# ==============================================================================
def draw_module5():
    fig, ax = plt.subplots(figsize=(18.0, 12.0), dpi=200)
    ax.set_xlim(0, 18.0)
    ax.set_ylim(0, 12.0)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    # Header
    draw_card(ax, 0.6, 10.5, 16.8, 1.2, bg='#5B21B6', border=BORDER_DARK, lw=2.5, radius=0.03, shadow=True)
    draw_icon(ax, 1.3, 11.1, icon_type='chain', size=0.45, fill_color=FILL_PURPLE, border_color='#FFFFFF')
    ax.text(2.0, 11.25, "MODULE 5: Tamper-Evident SHA-256 Hash-Chain Audit Ledger & Dashboard", 
            va='center', color='#FFFFFF', fontsize=20, fontweight='bold')
    ax.text(2.0, 10.8, "Chained Merkle-Damgard Blocks | Genesis Anchor | Traversal Verification | Intrusion Pinpointing", 
            va='center', color='#DDD6FE', fontsize=14.5)
    draw_pill(ax, 13.5, 10.82, "UNIT 3: HASH CHAIN", bg='#EDE9FE', border='#FFFFFF', text_color='#5B21B6', fs=13.5)

    # 4 Upper Cards: Ledger Blocks
    chain_blocks = [
        ("Genesis Block #0", "Prev: 0000...0000\nEvent: LEDGER_INIT\nHash: e7c22ffe18...\nStatus: Immutable Anchor\nBase Cryptographic Seed", 'database', 0.6, 5.8, 3.9, FILL_GRAY),
        ("Audit Block #1", "Prev: e7c22ffe18...\nEvent: METADATA_SCAN\nHash: 84a9f3b17c...\nStatus: Linked Verified\nGPS DMS Profiled", 'radar', 4.9, 5.8, 3.9, FILL_RED),
        ("Audit Block #2", "Prev: 84a9f3b17c...\nEvent: AES_ENCRYPTED\nHash: 51bc29fa41...\nStatus: Linked Verified\nCiphertext Vaulted", 'lock', 9.2, 5.8, 3.9, FILL_BLUE),
        ("Audit Block #3", "Prev: 51bc29fa41...\nEvent: KEY_SHREDDED\nHash: 9f03b211dc...\nStatus: Linked Verified\nServer Key Wiped to 0x00", 'fire', 13.5, 5.8, 3.9, FILL_PURPLE),
    ]
    for title, desc, itype, x, y, w, fcol in chain_blocks:
        draw_card(ax, x, y, w, 4.3, bg='#FFFFFF', border=BORDER_DARK, lw=2.0, radius=0.03, shadow=True)
        draw_icon(ax, x + 0.65, y + 3.6, icon_type=itype, size=0.38, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 1.25, y + 3.62, title, ha='left', va='center', color=BORDER_DARK, fontsize=18.5, fontweight='bold')
        ax.plot([x + 0.25, x + w - 0.25], [y + 3.05, y + 3.05], color='#E2E8F0', lw=1.5)
        ax.text(x + 0.3, y + 1.5, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=15.5, linespacing=1.4, fontfamily='monospace')
        if x < 13.0:
            ax.annotate('', xy=(x + w + 0.32, y + 2.1), xytext=(x + w + 0.05, y + 2.1),
                        arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=3.0))

    # Lower: Traversal Verification Section
    draw_card(ax, 0.6, 1.7, 16.8, 3.7, bg='#F0FDF4', border=BORDER_DARK, lw=2.2, radius=0.03, shadow=True)
    draw_icon(ax, 1.35, 4.75, icon_type='check', size=0.40, fill_color=FILL_GREEN, border_color=BORDER_DARK)
    ax.text(1.95, 4.75, "Full Mathematical Ledger Integrity Verification Algorithm", va='center', color='#15803D', fontsize=19, fontweight='bold')

    v_cards = [
        ("Step 1: Pointer Continuity", "• Verify b[i].prev == b[i-1].hash\n• Strict linear chronological chaining\n• Prevents block deletion or insertion\n• Continuous hash-pointer linking", 'chain', 0.9, 1.9, 5.0, FILL_PURPLE),
        ("Step 2: Hash Recomputation", "• Recompute SHA-256(i || prev || event)\n• Evaluates cryptographic Merkle chain\n• Matches recomputed digest vs stored\n• Verifies zero tampering in payloads", 'chip', 6.5, 1.9, 5.0, FILL_BLUE),
        ("Step 3: Intrusion Pinpoint", "• If mismatch detected: HALT immediately\n• Flag INTEGRITY_VIOLATION at Block #k\n• Instant mathematical breach localization\n• Non-repudiable forensic proof", 'fire', 12.1, 1.9, 5.0, FILL_RED),
    ]
    for title, desc, itype, x, y, w, fcol in v_cards:
        draw_card(ax, x, y, w, 2.4, bg='#FFFFFF', border=BORDER_DARK, lw=1.6, radius=0.02, shadow=False)
        draw_icon(ax, x + 0.55, y + 1.85, icon_type=itype, size=0.32, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 1.05, y + 1.88, title, ha='left', va='center', color=BORDER_DARK, fontsize=17, fontweight='bold')
        ax.text(x + 0.25, y + 0.75, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=15.5, linespacing=1.35)

    # Bottom Formula
    draw_card(ax, 0.6, 0.3, 16.8, 1.05, bg='#F8FAFC', border=BORDER_DARK, lw=1.8, radius=0.02, shadow=False)
    ax.text(9.0, 0.9, "Chained Block Hash: H_i = SHA-256( i || H_{i-1} || Event_Type || Event_Data || Timestamp )", 
            ha='center', va='center', color=BORDER_DARK, fontsize=16.5, fontweight='bold', fontfamily='monospace')
    ax.text(9.0, 0.55, "Tamper Detection Rule: If H_i' != Stored_H_i -> ALERT: Intrusion Pinpointed at Block #i", 
            ha='center', va='center', color='#5B21B6', fontsize=16.5, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '05_module5_hash_chain_audit_white.png')
    plt.savefig(path, bbox_inches='tight', dpi=200)
    plt.close()
    print(f"Generated {path} with massive 16-20pt text")

if __name__ == '__main__':
    draw_module1()
    draw_module2()
    draw_module3()
    draw_module4()
    draw_module5()
    print("ALL 5 MODULE DIAGRAMS GENERATED WITH MASSIVE 16-20pt TEXT!")
