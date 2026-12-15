import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs('diagrams', exist_ok=True)
os.makedirs('static/img/diagrams', exist_ok=True)

# ==============================================================================
# WHITE SCHEMATIC PRESENTATION PALETTE (High Legibility Size 12-14)
# ==============================================================================
BG_CANVAS      = '#FFFFFF'   # Crisp white canvas
BG_SUBTLE      = '#F8FAFC'   # Light slate background
CARD_BG        = '#FFFFFF'   # Pure white card surface
BORDER_DARK    = '#0F172A'   # Black / Dark navy schematic outline
BORDER_MUTED   = '#CBD5E1'   # Subtle divider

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

TEXT_BLACK     = '#0F172A'   # Main dark black text
TEXT_SECONDARY = '#1E293B'   # Crisp secondary text (very legible)
TEXT_MUTED     = '#475569'   # Readable muted text

# ==============================================================================
# DRAWING UTILITIES
# ==============================================================================
def draw_white_card(ax, x, y, w, h, bg=CARD_BG, border=BORDER_DARK, lw=1.8, radius=0.03, shadow=True):
    """Draws a clean white card with an optional soft drop shadow for presentation clarity."""
    if shadow:
        s_box = patches.FancyBboxPatch(
            (x + 0.08, y - 0.08), w, h,
            boxstyle=f"round,pad=0,rounding_size={radius}",
            facecolor='#E2E8F0', edgecolor='none', zorder=1
        )
        ax.add_patch(s_box)
    
    card = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=bg, edgecolor=border, linewidth=lw, zorder=2
    )
    ax.add_patch(card)
    return card

def draw_schematic_pill(ax, x, y, text, bg=FILL_AMBER, border=BORDER_DARK, text_color=TEXT_BLACK, fs=12):
    """Draws a crisp status pill with large legible font (12pt)."""
    w = len(text) * 0.11 + 0.55
    h = 0.52
    pill = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size=0.22",
        facecolor=bg, edgecolor=border, linewidth=1.5, zorder=4
    )
    ax.add_patch(pill)
    ax.text(x + w/2, y + h/2, text, ha='center', va='center', color=text_color,
            fontsize=fs, fontweight='bold', zorder=5)
    return w

def draw_schematic_icon(ax, cx, cy, icon_type='shield', size=0.42, fill_color=FILL_AMBER, border_color=BORDER_DARK):
    """Draws a prominent black schematic vector icon badge with matching pastel fill."""
    circle = patches.Circle((cx, cy), size, facecolor=fill_color, edgecolor=border_color, linewidth=2.0, zorder=3)
    ax.add_patch(circle)
    r = size * 0.56
    c_line = BORDER_DARK

    if icon_type == 'shield':
        pts = [[cx - r, cy + r*0.6], [cx + r, cy + r*0.6], [cx + r*0.8, cy - r*0.2], [cx, cy - r], [cx - r*0.8, cy - r*0.2]]
        ax.add_patch(patches.Polygon(pts, closed=True, facecolor=c_line, edgecolor='none', zorder=4))
        ax.add_patch(patches.Circle((cx, cy + r*0.1), r*0.26, facecolor=fill_color, zorder=5))

    elif icon_type == 'lock':
        ax.add_patch(patches.Rectangle((cx - r*0.65, cy - r*0.65), r*1.3, r*0.95, facecolor=c_line, zorder=4))
        ax.add_patch(patches.Arc((cx, cy + r*0.3), r*0.85, r*1.0, angle=0, theta1=0, theta2=180, color=c_line, lw=2.8, zorder=4))
        ax.add_patch(patches.Circle((cx, cy - r*0.15), r*0.2, facecolor=fill_color, zorder=5))

    elif icon_type == 'key':
        ax.add_patch(patches.Circle((cx - r*0.35, cy), r*0.45, facecolor='none', edgecolor=c_line, lw=2.5, zorder=4))
        ax.plot([cx + r*0.1, cx + r*0.95], [cy, cy], color=c_line, lw=2.8, zorder=4)
        ax.plot([cx + r*0.65, cx + r*0.65], [cy, cy - r*0.4], color=c_line, lw=2.5, zorder=4)
        ax.plot([cx + r*0.9, cx + r*0.9], [cy, cy - r*0.4], color=c_line, lw=2.5, zorder=4)

    elif icon_type == 'radar':
        ax.add_patch(patches.Circle((cx, cy), r*0.85, facecolor='none', edgecolor=c_line, lw=1.8, zorder=4))
        ax.add_patch(patches.Circle((cx, cy), r*0.45, facecolor='none', edgecolor=c_line, lw=1.8, zorder=4))
        ax.plot([cx - r, cx + r], [cy, cy], color=c_line, lw=1.8, zorder=4)
        ax.plot([cx, cx], [cy - r, cy + r], color=c_line, lw=1.8, zorder=4)
        ax.add_patch(patches.Circle((cx + r*0.35, cy + r*0.35), r*0.18, facecolor='#DC2626', zorder=5))

    elif icon_type == 'chip':
        ax.add_patch(patches.Rectangle((cx - r*0.65, cy - r*0.65), r*1.3, r*1.3, facecolor=c_line, zorder=4))
        ax.add_patch(patches.Rectangle((cx - r*0.38, cy - r*0.38), r*0.76, r*0.76, facecolor=fill_color, zorder=5))
        for off in [-r*0.38, 0, r*0.38]:
            ax.plot([cx + off, cx + off], [cy + r*0.65, cy + r*1.05], color=c_line, lw=2.0, zorder=3)
            ax.plot([cx + off, cx + off], [cy - r*0.65, cy - r*1.05], color=c_line, lw=2.0, zorder=3)
            ax.plot([cx + r*0.65, cx + r*1.05], [cy + off, cy + off], color=c_line, lw=2.0, zorder=3)
            ax.plot([cx - r*0.65, cx - r*1.05], [cy + off, cy + off], color=c_line, lw=2.0, zorder=3)

    elif icon_type == 'chain':
        ax.add_patch(patches.Ellipse((cx - r*0.35, cy), r*1.0, r*0.55, angle=35, facecolor='none', edgecolor=c_line, lw=2.8, zorder=4))
        ax.add_patch(patches.Ellipse((cx + r*0.35, cy), r*1.0, r*0.55, angle=35, facecolor='none', edgecolor=c_line, lw=2.8, zorder=4))

    elif icon_type == 'fire':
        pts = [[cx, cy + r*0.95], [cx + r*0.65, cy + r*0.25], [cx + r*0.75, cy - r*0.65], [cx + r*0.35, cy - r*0.95],
               [cx, cy - r*0.45], [cx - r*0.35, cy - r*0.95], [cx - r*0.75, cy - r*0.65], [cx - r*0.65, cy + r*0.25]]
        ax.add_patch(patches.Polygon(pts, closed=True, facecolor=c_line, zorder=4))
        ax.add_patch(patches.Circle((cx, cy - r*0.3), r*0.28, facecolor='#DC2626', zorder=5))

    elif icon_type == 'database':
        for dy in [r*0.45, 0, -r*0.45]:
            ax.add_patch(patches.Ellipse((cx, cy + dy), r*1.4, r*0.48, facecolor=c_line, edgecolor=fill_color, lw=1.5, zorder=4))

    elif icon_type == 'clock':
        ax.add_patch(patches.Circle((cx, cy), r*0.88, facecolor='none', edgecolor=c_line, lw=2.5, zorder=4))
        ax.plot([cx, cx], [cy, cy + r*0.55], color=c_line, lw=2.8, zorder=5)
        ax.plot([cx, cx + r*0.45], [cy, cy], color=c_line, lw=2.5, zorder=5)

    elif icon_type == 'check':
        ax.add_patch(patches.Circle((cx, cy), r*0.85, facecolor=c_line, zorder=4))
        ax.plot([cx - r*0.42, cx - r*0.1, cx + r*0.5], [cy, cy - r*0.35, cy + r*0.4],
                color=fill_color, lw=3.2, solid_capstyle='round', zorder=5)

# ==============================================================================
# DIAGRAM 0: MASTER ARCHITECTURE (SIZE 12-14 TEXT)
# ==============================================================================
def draw_master_architecture_white():
    fig, ax = plt.subplots(figsize=(26.0, 20.0), dpi=220)
    ax.set_xlim(0, 26.0)
    ax.set_ylim(0, 20.0)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    # Top Master Header Banner
    draw_white_card(ax, 0.8, 18.0, 24.4, 1.45, bg='#0F294A', border=BORDER_DARK, lw=2.2, radius=0.03, shadow=True)
    draw_schematic_icon(ax, 1.6, 18.72, icon_type='shield', size=0.48, fill_color=FILL_AMBER, border_color='#FFFFFF')
    ax.text(2.35, 18.9, "PRIVACYLENS // ADVANCED CRYPTOGRAPHIC MEDIA DEFENSE ARCHITECTURE", 
            ha='left', va='center', color='#FFFFFF', fontsize=19, fontweight='bold')
    ax.text(2.35, 18.4, "Multi-Tier Zero-Trust Architecture: Deterministic Sanitization | TAAC Cascade | 2-of-2 Ephemeral Sharding | SHA-256 Ledger", 
            ha='left', va='center', color='#93C5FD', fontsize=13)
    draw_schematic_pill(ax, 21.0, 18.45, "NIST FIPS 197 / AEAD", bg='#DBEAFE', border='#FFFFFF', text_color='#1E3A8A', fs=12)

    # --------------------------------------------------------------------------
    # TIER 1: Presentation Tier
    # --------------------------------------------------------------------------
    draw_white_card(ax, 0.8, 14.1, 24.4, 3.55, bg='#F8FAFC', border=BORDER_DARK, lw=1.8, radius=0.03, shadow=True)
    draw_white_card(ax, 0.8, 16.85, 24.4, 0.8, bg='#1E3A8A', border=BORDER_DARK, lw=1.5, radius=0.02, shadow=False)
    draw_schematic_icon(ax, 1.5, 17.25, icon_type='radar', size=0.30, fill_color=FILL_CYAN, border_color='#FFFFFF')
    ax.text(2.0, 17.25, "TIER 1: Client Presentation Tier — Glassmorphism Web Workspaces & Interfaces", 
            va='center', color='#FFFFFF', fontsize=15, fontweight='bold')

    ui_cards = [
        ("Identity & Vault", "• RSA-2048 Key Minting\n• PBKDF2-SHA256 Derivation\n• Password Key Derivation", 'lock', 1.05, 14.35, 3.75, FILL_BLUE, STROKE_BLUE),
        ("Metadata Profiler", "• Binary EXIF Scanner\n• GPS Threat HUD (0-100)\n• Location Leak Analyzer", 'radar', 5.0, 14.35, 3.75, FILL_RED, STROKE_RED),
        ("Sanitize Studio", "• 3-Stage Visual Pipeline\n• 2D Transposition Matrix\n• Anti-Steganography Scrub", 'chip', 8.95, 14.35, 3.75, FILL_GREEN, STROKE_GREEN),
        ("Encrypt & Split-Key", "• AES-256-GCM AEAD Engine\n• 2-of-2 Key Sharding\n• DEK = K_tok XOR K_srv", 'key', 12.9, 14.35, 3.75, FILL_AMBER, STROKE_AMBER),
        ("Recipient Viewer", "• In-Memory RAM Decrypt\n• Volatile Canvas Blob\n• Zero Hard-Disk Writes", 'clock', 16.85, 14.35, 3.75, FILL_CYAN, STROKE_CYAN),
        ("Attack Lab", "• Bit-Flip / GMAC Tamper Lab\n• Zeroized Entropy Test\n• Live Breach Verification", 'fire', 20.8, 14.35, 4.15, FILL_PURPLE, STROKE_PURPLE),
    ]
    for title, desc, itype, x, y, w, fcol, scol in ui_cards:
        draw_white_card(ax, x, y, w, 2.25, bg='#FFFFFF', border=BORDER_DARK, lw=1.4, radius=0.02, shadow=False)
        draw_schematic_icon(ax, x + 0.45, y + 1.65, icon_type=itype, size=0.30, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 0.9, y + 1.68, title, ha='left', va='center', color=scol, fontsize=13.5, fontweight='bold')
        ax.text(x + 0.22, y + 0.75, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=12, linespacing=1.3)

    # Connector 1 -> 2
    ax.annotate('', xy=(13.0, 13.55), xytext=(13.0, 14.1), arrowprops=dict(arrowstyle="<->", color=BORDER_DARK, lw=2.6))
    ax.text(13.3, 13.82, "RESTful JSON APIs & Ephemeral Volatile In-Memory Streaming", color=TEXT_BLACK, fontsize=13, fontweight='bold')

    # --------------------------------------------------------------------------
    # TIER 2: Core Engine Pillars (Font Size 12-14)
    # --------------------------------------------------------------------------
    draw_white_card(ax, 0.8, 8.4, 24.4, 4.9, bg='#F8FAFC', border=BORDER_DARK, lw=1.8, radius=0.03, shadow=True)
    draw_white_card(ax, 0.8, 12.5, 24.4, 0.8, bg='#0E7490', border=BORDER_DARK, lw=1.5, radius=0.02, shadow=False)
    draw_schematic_icon(ax, 1.5, 12.9, icon_type='chip', size=0.30, fill_color=FILL_GREEN, border_color='#FFFFFF')
    ax.text(2.0, 12.9, "TIER 2: Core Cryptographic Engine & Modular Pipelines (Full Protocol Expansions)", 
            va='center', color='#FFFFFF', fontsize=15, fontweight='bold')

    engine_cards = [
        ("MODULE 1\nMetadata Profiler", 
         "• EXIF: Exchangeable Image File Format\n• GPS DMS: Degree-Minute-Second Mapping\n• Threat Score: 0-100 Heuristic Risk Index\n• RSA-OAEP: Asymmetric Provenance Vault", 
         'radar', 1.05, 8.65, 4.45, FILL_RED, STROKE_RED),
        ("MODULE 2\nSanitization Matrix", 
         "• APP1 Segment: Binary EXIF Stripping\n• 2D Permutation: Keyed Block Shuffling\n• Anti-Stego: Bit-Depth Normalization\n• pHash: 64-bit DCT Perceptual Attestation", 
         'shield', 5.8, 8.65, 4.45, FILL_GREEN, STROKE_GREEN),
        ("MODULE 3\nAuthenticated Cipher", 
         "• AES-256-GCM: Galois/Counter Mode AEAD\n• Nonce / IV: 96-bit CSPRNG Vector\n• GMAC: Galois Message Authentication\n• Finite Field: GF(2^128) Polynomial Math", 
         'lock', 10.55, 8.65, 4.55, FILL_BLUE, STROKE_BLUE),
        ("MODULE 4\nEphemeral Split-Key", 
         "• XOR Sharding: DEK = K_tok ⊕ K_server\n• Shannon Secrecy: H(DEK|K_tok) = 256 bits\n• Memory Zeroization: 0x00 Null Shred\n• TTL Scheduler: Auto Expiration Timer", 
         'key', 15.4, 8.65, 4.55, FILL_AMBER, STROKE_AMBER),
        ("MODULE 5\nHash-Chain Ledger", 
         "• SHA-256: Secure Hash Algorithm\n• Merkle Chaining: H_i = SHA256(i||H_prev||..)\n• Traversal: Continuous Chain Verification\n• Intrusion Pinpoint: Exact Block Isolation", 
         'chain', 20.25, 8.65, 4.75, FILL_PURPLE, STROKE_PURPLE),
    ]
    for title, desc, itype, x, y, w, fcol, scol in engine_cards:
        draw_white_card(ax, x, y, w, 3.65, bg='#FFFFFF', border=BORDER_DARK, lw=1.6, radius=0.02, shadow=False)
        patches.FancyBboxPatch((x, y + 2.5), w, 1.15, boxstyle="round,pad=0,rounding_size=0.02",
                               facecolor=fcol, edgecolor='none', zorder=2)
        draw_schematic_icon(ax, x + 0.55, y + 3.05, icon_type=itype, size=0.32, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 1.05, y + 3.05, title, ha='left', va='center', color=BORDER_DARK, fontsize=14, fontweight='bold')
        ax.text(x + 0.25, y + 1.25, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=12.5, linespacing=1.35)

    # Connector 2 -> 3
    ax.annotate('', xy=(13.0, 7.85), xytext=(13.0, 8.4), arrowprops=dict(arrowstyle="<->", color=BORDER_DARK, lw=2.6))
    ax.text(13.3, 8.12, "2-of-2 Key Sharding (XOR) & Ephemeral Access Distribution Bus", color=TEXT_BLACK, fontsize=13, fontweight='bold')

    # --------------------------------------------------------------------------
    # TIER 3: Cryptographic Protocol & Lifecycle (Font Size 12-14)
    # --------------------------------------------------------------------------
    draw_white_card(ax, 0.8, 3.85, 24.4, 3.8, bg='#F8FAFC', border=BORDER_DARK, lw=1.8, radius=0.03, shadow=True)
    draw_white_card(ax, 0.8, 6.85, 24.4, 0.8, bg='#B45309', border=BORDER_DARK, lw=1.5, radius=0.02, shadow=False)
    draw_schematic_icon(ax, 1.5, 7.25, icon_type='clock', size=0.30, fill_color=FILL_AMBER, border_color='#FFFFFF')
    ax.text(2.0, 7.25, "TIER 3: Cryptographic Protocol Operations & Self-Destruction Lifecycle", 
            va='center', color='#FFFFFF', fontsize=15, fontweight='bold')

    p_steps = [
        ("1. Key Ingestion", "• CSPRNG 256-bit DEK\n• Data Encryption Key\n• Encrypt Clean Raster", 'chip', 1.05, 4.15, 3.65, FILL_BLUE),
        ("2. XOR Sharding", "• Shard A: K_tok (URL)\n• Shard B: K_srv (TTL)\n• 2-of-2 Secret Split", 'key', 4.95, 4.15, 3.65, FILL_AMBER),
        ("3. Ephemeral Link", "• URL Hash Isolation\n• (#key=ShardA Anchor)\n• Server Blind to Key", 'lock', 8.85, 4.15, 3.75, FILL_GREEN),
        ("4. RAM Decrypt", "• DEK = K_tok ⊕ K_srv\n• In-Memory Stream\n• Zero Disk Writes", 'check', 12.85, 4.15, 3.75, FILL_CYAN),
        ("5. Zeroization", "• TTL Expiry / Burn\n• Server Shard -> 0x00\n• Memory Shredding", 'fire', 16.85, 4.15, 3.75, FILL_RED),
        ("6. Entropy Wall", "• 2^256 Keyspace Size\n• Decrypt Odds = 0.0%\n• Shannon Barrier", 'shield', 20.85, 4.15, 4.1, FILL_PURPLE),
    ]
    for i, (title, desc, itype, x, y, w, fcol) in enumerate(p_steps):
        draw_white_card(ax, x, y, w, 2.45, bg='#FFFFFF', border=BORDER_DARK, lw=1.4, radius=0.02, shadow=False)
        draw_schematic_icon(ax, x + 0.45, y + 1.85, icon_type=itype, size=0.30, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 0.9, y + 1.88, title, ha='left', va='center', color=BORDER_DARK, fontsize=13.5, fontweight='bold')
        ax.text(x + 0.22, y + 0.85, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=12, linespacing=1.3)
        if i < len(p_steps) - 1:
            ax.annotate('', xy=(x + w + 0.22, y + 1.25), xytext=(x + w + 0.04, y + 1.25),
                        arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.6))

    # Connector 3 -> 4
    ax.annotate('', xy=(13.0, 3.3), xytext=(13.0, 3.85), arrowprops=dict(arrowstyle="<->", color=BORDER_DARK, lw=2.6))

    # --------------------------------------------------------------------------
    # TIER 4: Persistence Tier (Font Size 12-14)
    # --------------------------------------------------------------------------
    draw_white_card(ax, 0.8, 0.5, 24.4, 2.65, bg='#F8FAFC', border=BORDER_DARK, lw=1.8, radius=0.03, shadow=True)
    draw_white_card(ax, 0.8, 2.35, 24.4, 0.8, bg='#475569', border=BORDER_DARK, lw=1.5, radius=0.02, shadow=False)
    draw_schematic_icon(ax, 1.5, 2.75, icon_type='database', size=0.30, fill_color=FILL_PURPLE, border_color='#FFFFFF')
    ax.text(2.0, 2.75, "TIER 4: Persistence, Vault Storage & Cryptographic Ledger", 
            va='center', color='#FFFFFF', fontsize=15, fontweight='bold')

    db_items = [
        ("SQLite Relational Database (privacylens.db)", 
         "Tables: users, media_records, ephemeral_tokens, audit_ledger\nMaintains relational metadata indexes, user credentials, and active token states", 
         'database', 1.05, 0.72, 7.45, FILL_PURPLE),
        ("Encrypted Media Binary Vault (/vault/)", 
         "AES-256-GCM Binary Ciphertext Storage (enc_*.bin)\nIsolated physical ciphertext storage completely separated from original media", 
         'lock', 8.8, 0.72, 7.7, FILL_BLUE),
        ("Owner RSA Provenance Cryptovault", 
         "Asymmetrically Sealed Metadata Archives (RSA-OAEP-2048 Envelope)\nAccessible strictly via Owner Private Key for legal copyright and camera verification", 
         'shield', 16.8, 0.72, 8.15, FILL_GREEN),
    ]
    for title, desc, itype, x, y, w, fcol in db_items:
        draw_white_card(ax, x, y, w, 1.45, bg='#FFFFFF', border=BORDER_DARK, lw=1.4, radius=0.02, shadow=False)
        draw_schematic_icon(ax, x + 0.45, y + 0.72, icon_type=itype, size=0.28, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 0.9, y + 1.05, title, ha='left', va='center', color=BORDER_DARK, fontsize=13.5, fontweight='bold')
        ax.text(x + 0.9, y + 0.45, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=12, linespacing=1.25)

    plt.tight_layout()
    path_white = os.path.join('diagrams', '00_complete_architecture_workflow_white.png')
    plt.savefig(path_white, bbox_inches='tight', dpi=220)
    plt.close()
    print(f"Generated {path_white} with large 12-14pt fonts")

# ==============================================================================
# MODULE 1 WHITE SCHEMATIC (SIZE 12-14 TEXT)
# ==============================================================================
def draw_module1_white():
    fig, ax = plt.subplots(figsize=(20.0, 13.0), dpi=220)
    ax.set_xlim(0, 20.0)
    ax.set_ylim(0, 13.0)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    # Top Header
    draw_white_card(ax, 0.8, 11.4, 18.4, 1.25, bg='#991B1B', border=BORDER_DARK, lw=2.2, radius=0.04, shadow=True)
    draw_schematic_icon(ax, 1.6, 12.02, icon_type='radar', size=0.42, fill_color=FILL_RED, border_color='#FFFFFF')
    ax.text(2.3, 12.15, "MODULE 1: Metadata Profiler, Threat Engine & Dual-Vault Generator", 
            va='center', color='#FFFFFF', fontsize=17, fontweight='bold')
    ax.text(2.3, 11.75, "Binary EXIF Ingestion | GPS Rational Conversion | Threat Scoring | Asymmetric RSA-OAEP Vault", 
            va='center', color='#FECACA', fontsize=13)
    draw_schematic_pill(ax, 15.6, 11.78, "UNIT 2: RSA-OAEP", bg='#FEE2E2', border='#FFFFFF', text_color='#991B1B', fs=12)

    steps = [
        ("1. Media Ingestion", "• Ingest JPEG/PNG bytes\n• Read binary file headers\n• Detect image magic bytes\n• Stream into secure buffer", 'chip', 0.8, 7.3, 4.25, FILL_BLUE),
        ("2. Binary EXIF Scan", "• Parse APP1 Tag (0xFFE1)\n• Extract GPS, Camera Model,\n  Timestamp & Serial Numbers\n• Map raw IFD structures", 'radar', 5.45, 7.3, 4.35, FILL_RED),
        ("3. GPS Decimal Calc", "• Convert DMS to Decimal\n  Lat/Lon = D + M/60 + S/3600\n• High-precision geospatial\n  location risk mapping", 'clock', 10.15, 7.3, 4.35, FILL_CYAN),
        ("4. Threat Profiling", "• Privacy Threat Score (0-100)\n• Risk: Critical/High/Low\n• Vulnerability classification\n• Automated risk report", 'fire', 14.85, 7.3, 4.35, FILL_AMBER),
    ]
    for title, desc, itype, x, y, w, fcol in steps:
        draw_white_card(ax, x, y, w, 3.65, bg='#FFFFFF', border=BORDER_DARK, lw=1.6, radius=0.03, shadow=True)
        draw_schematic_icon(ax, x + 0.6, y + 2.95, icon_type=itype, size=0.34, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 1.15, y + 2.98, title, ha='left', va='center', color=BORDER_DARK, fontsize=14, fontweight='bold')
        ax.text(x + 0.3, y + 1.45, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=12.5, linespacing=1.35)
        if x < 14.0:
            ax.annotate('', xy=(x + w + 0.32, y + 1.8), xytext=(x + w + 0.05, y + 1.8),
                        arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.8))

    # Dual Split Branches
    ax.annotate('', xy=(17.0, 6.2), xytext=(17.0, 7.3), arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.6))
    ax.annotate('', xy=(5.2, 6.2), xytext=(17.0, 7.3), arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.6))

    # Branch A
    draw_white_card(ax, 0.8, 2.2, 8.8, 3.8, bg='#F0FDF4', border=BORDER_DARK, lw=1.8, radius=0.03, shadow=True)
    draw_schematic_icon(ax, 1.6, 5.25, icon_type='check', size=0.34, fill_color=FILL_GREEN, border_color=BORDER_DARK)
    ax.text(2.2, 5.25, "Branch A: Public Sanitization Stream", va='center', color=STROKE_GREEN, fontsize=14.5, fontweight='bold')
    ax.text(1.2, 3.45, "• Complete EXIF/APP1 stripping (Exchangeable Image Format)\n• Sterilized raster payload forwarded directly to Module 2\n• Zero physical location or camera serial exposure to recipients\n• Guaranteed clean byte stream for recipient sharing", 
            ha='left', va='center', color=TEXT_SECONDARY, fontsize=12.5, linespacing=1.4)

    # Branch B
    draw_white_card(ax, 10.4, 2.2, 8.8, 3.8, bg='#FAF5FF', border=BORDER_DARK, lw=1.8, radius=0.03, shadow=True)
    draw_schematic_icon(ax, 11.2, 5.25, icon_type='shield', size=0.34, fill_color=FILL_PURPLE, border_color=BORDER_DARK)
    ax.text(11.8, 5.25, "Branch B: Owner Provenance Cryptovault", va='center', color=STROKE_PURPLE, fontsize=14.5, fontweight='bold')
    ax.text(10.8, 3.45, "• Hybrid Envelope Encryption: AES-256-GCM + RSA-OAEP-2048\n• Raw EXIF encrypted under Owner's Public Key (n, e)\n• Full legal proof & forensic provenance preserved securely\n• Owner can prove original copyright without public privacy leaks", 
            ha='left', va='center', color=TEXT_SECONDARY, fontsize=12.5, linespacing=1.4)

    # Formula Box
    draw_white_card(ax, 0.8, 0.5, 18.4, 1.25, bg='#F8FAFC', border=BORDER_DARK, lw=1.6, radius=0.02, shadow=False)
    ax.text(10.0, 1.12, "Cryptographic Formulation: Vault = RSA-OAEP_Pub(K_aes) || AES-GCM_K_aes(EXIF)", 
            ha='center', va='center', color=BORDER_DARK, fontsize=13, fontweight='bold', fontfamily='monospace')
    ax.text(10.0, 0.78, "GPS Decimal Conversion: Lat_Dec = Degrees + (Minutes / 60) + (Seconds / 3600)", 
            ha='center', va='center', color='#991B1B', fontsize=13, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '01_module1_metadata_profiler_white.png')
    plt.savefig(path, bbox_inches='tight', dpi=220)
    plt.close()
    print(f"Generated {path} with large 12-14pt fonts")

# ==============================================================================
# MODULE 2 WHITE SCHEMATIC (SIZE 12-14 TEXT)
# ==============================================================================
def draw_module2_white():
    fig, ax = plt.subplots(figsize=(20.0, 13.0), dpi=220)
    ax.set_xlim(0, 20.0)
    ax.set_ylim(0, 13.0)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    draw_white_card(ax, 0.8, 11.4, 18.4, 1.25, bg='#065F46', border=BORDER_DARK, lw=2.2, radius=0.04, shadow=True)
    draw_schematic_icon(ax, 1.6, 12.02, icon_type='shield', size=0.42, fill_color=FILL_GREEN, border_color='#FFFFFF')
    ax.text(2.3, 12.15, "MODULE 2: Sensitive Metadata Removal & Classical Transposition Pre-processor", 
            va='center', color='#FFFFFF', fontsize=17, fontweight='bold')
    ax.text(2.3, 11.75, "Raster Deconstruction | 2D Spatial Block Permutation | Anti-Steganography | pHash Attestation", 
            va='center', color='#A7F3D0', fontsize=13)
    draw_schematic_pill(ax, 15.3, 11.78, "UNIT 1: TRANSPOSITION", bg='#D1FAE5', border='#FFFFFF', text_color='#065F46', fs=12)

    steps = [
        ("1. Raster Decoding", "• Deconstruct JPEG/PNG to\n  raw RGB pixel tensor matrix\n• Drop all binary file markers\n• Zero header metadata leakage", 'chip', 0.8, 7.3, 4.25, FILL_BLUE),
        ("2. 2D Transposition", "• Syllabus Unit 1: Permutation\n• Keyed Block Spatial Shuffle\n• 16x16 pixel block permutation\n• Eliminates visual correlation", 'key', 5.45, 7.3, 4.35, FILL_AMBER),
        ("3. Anti-Stego Scrub", "• Bit-depth pixel normalization\n• Purge hidden LSB watermarks\n• Sterilize data chunks & text\n• Strip covert channels", 'radar', 10.15, 7.3, 4.35, FILL_RED),
        ("4. Clean Re-encode", "• Fresh sanitized image raster\n• Rebuilt clean markers\n• Verified 0 remaining tags\n• Ready for modern encryption", 'check', 14.85, 7.3, 4.35, FILL_GREEN),
    ]
    for title, desc, itype, x, y, w, fcol in steps:
        draw_white_card(ax, x, y, w, 3.65, bg='#FFFFFF', border=BORDER_DARK, lw=1.6, radius=0.03, shadow=True)
        draw_schematic_icon(ax, x + 0.6, y + 2.95, icon_type=itype, size=0.34, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 1.15, y + 2.98, title, ha='left', va='center', color=BORDER_DARK, fontsize=14, fontweight='bold')
        ax.text(x + 0.3, y + 1.45, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=12.5, linespacing=1.35)
        if x < 14.0:
            ax.annotate('', xy=(x + w + 0.32, y + 1.8), xytext=(x + w + 0.05, y + 1.8),
                        arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.8))

    # Dual Attestation Cards
    draw_white_card(ax, 0.8, 2.2, 8.8, 4.0, bg='#F0FDFA', border=BORDER_DARK, lw=1.8, radius=0.03, shadow=True)
    draw_schematic_icon(ax, 1.6, 5.35, icon_type='radar', size=0.34, fill_color=FILL_CYAN, border_color=BORDER_DARK)
    ax.text(2.2, 5.35, "Perceptual Fidelity Check (pHash)", va='center', color=STROKE_CYAN, fontsize=14.5, fontweight='bold')
    ax.text(1.2, 3.65, "• 64-bit Discrete Cosine Transform (DCT) Perceptual Hash\n• Hamming Distance: D_H(pHash_orig, pHash_clean) = 0\n• Mathematically verifies 100% human visual clarity is preserved\n• Zero compression artifacts or noticeable pixel distortion", 
            ha='left', va='center', color=TEXT_SECONDARY, fontsize=12.5, linespacing=1.4)

    draw_white_card(ax, 10.4, 2.2, 8.8, 4.0, bg='#FFFBEB', border=BORDER_DARK, lw=1.8, radius=0.03, shadow=True)
    draw_schematic_icon(ax, 11.2, 5.35, icon_type='check', size=0.34, fill_color=FILL_AMBER, border_color=BORDER_DARK)
    ax.text(11.8, 5.35, "Cryptographic Integrity Attestation", va='center', color=STROKE_AMBER, fontsize=14.5, fontweight='bold')
    ax.text(10.8, 3.65, "• SHA-256 before sanitization vs SHA-256 after sanitization\n• Cryptographic confirmation of binary modification\n• Verification check: Exactly 0 EXIF/APP1 bytes remain in asset\n• Binary Hash Mismatch proves complete metadata obliteration", 
            ha='left', va='center', color=TEXT_SECONDARY, fontsize=12.5, linespacing=1.4)

    # Formula Box
    draw_white_card(ax, 0.8, 0.5, 18.4, 1.25, bg='#F8FAFC', border=BORDER_DARK, lw=1.6, radius=0.02, shadow=False)
    ax.text(10.0, 1.12, "Classical Formulation: pi(x, y) = Keyed_Permutation_Seed(B_k)", 
            ha='center', va='center', color=BORDER_DARK, fontsize=13, fontweight='bold', fontfamily='monospace')
    ax.text(10.0, 0.78, "Perceptual Attestation: D_H(pHash_orig, pHash_clean) = sum(bit_A XOR bit_B) == 0", 
            ha='center', va='center', color='#065F46', fontsize=13, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '02_module2_sanitization_transposition_white.png')
    plt.savefig(path, bbox_inches='tight', dpi=220)
    plt.close()
    print(f"Generated {path} with large 12-14pt fonts")

# ==============================================================================
# MODULE 3 WHITE SCHEMATIC (SIZE 12-14 TEXT)
# ==============================================================================
def draw_module3_white():
    fig, ax = plt.subplots(figsize=(20.0, 13.0), dpi=220)
    ax.set_xlim(0, 20.0)
    ax.set_ylim(0, 13.0)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    draw_white_card(ax, 0.8, 11.4, 18.4, 1.25, bg='#1E3A8A', border=BORDER_DARK, lw=2.2, radius=0.04, shadow=True)
    draw_schematic_icon(ax, 1.6, 12.02, icon_type='lock', size=0.42, fill_color=FILL_BLUE, border_color='#FFFFFF')
    ax.text(2.3, 12.15, "MODULE 3: Authenticated Media Encryption & Cryptographic Tamper Defense", 
            va='center', color='#FFFFFF', fontsize=17, fontweight='bold')
    ax.text(2.3, 11.75, "AES-256-GCM AEAD | 96-bit Nonce | Counter Diffusion | Galois Field GF(2^128) Tag", 
            va='center', color='#BFDBFE', fontsize=13)
    draw_schematic_pill(ax, 15.5, 11.78, "UNIT 2: AES-256-GCM", bg='#DBEAFE', border='#FFFFFF', text_color='#1E3A8A', fs=12)

    flow = [
        ("Sanitized Raster", "• Clean payload bytes P\n• Sterilized raster matrix\n• Transposition completed\n• Forwarded from Module 2", 'chip', 0.8, 7.3, 4.25, FILL_GREEN),
        ("CSPRNG Minting", "• 256-bit DEK key generation\n• 96-bit Nonce / IV vector\n• os.urandom(32) entropy\n• Non-repeating nonce rule", 'key', 5.45, 7.3, 4.35, FILL_AMBER),
        ("AES-GCM Core", "• Counter Mode Stream Cipher:\n  C_i = P_i ⊕ AES_K(CTR_i)\n• High throughput diffusion\n• Block parallelized stream", 'lock', 10.15, 7.3, 4.35, FILL_BLUE),
        ("Galois GMAC Tag", "• GHASH over field GF(2^128)\n• 128-bit Authentication Tag\n• Cryptographic integrity tag\n• Single-pass AEAD defense", 'shield', 14.85, 7.3, 4.35, FILL_PURPLE),
    ]
    for title, desc, itype, x, y, w, fcol in flow:
        draw_white_card(ax, x, y, w, 3.65, bg='#FFFFFF', border=BORDER_DARK, lw=1.6, radius=0.03, shadow=True)
        draw_schematic_icon(ax, x + 0.6, y + 2.95, icon_type=itype, size=0.34, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 1.15, y + 2.98, title, ha='left', va='center', color=BORDER_DARK, fontsize=14, fontweight='bold')
        ax.text(x + 0.3, y + 1.45, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=12.5, linespacing=1.35)
        if x < 14.0:
            ax.annotate('', xy=(x + w + 0.32, y + 1.8), xytext=(x + w + 0.05, y + 1.8),
                        arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.8))

    # Tamper Defense Box
    draw_white_card(ax, 0.8, 2.1, 18.4, 4.2, bg='#FEF2F2', border=BORDER_DARK, lw=1.8, radius=0.03, shadow=True)
    draw_schematic_icon(ax, 1.6, 5.5, icon_type='fire', size=0.34, fill_color=FILL_RED, border_color=BORDER_DARK)
    ax.text(2.2, 5.5, "Galois/Counter Mode (GCM) Tamper Detection Mechanism", va='center', color='#991B1B', fontsize=15, fontweight='bold')

    td_cards = [
        ("1. Ciphertext Mutation", "• Attacker flips 1 bit in storage:\n  C'[i] = C[i] ⊕ 0x01\n• Simulates storage tampering\n• Single bit-flip intrusion", 'fire', 1.1, 2.4, 5.6, FILL_RED),
        ("2. GMAC Tag Recompute", "• Recipient evaluates GHASH over\n  finite Galois Field GF(2^128)\n• Recomputes expected tag T'\n• Detects polynomial divergence", 'chip', 7.15, 2.4, 5.7, FILL_AMBER),
        ("3. Tamper Rejection", "• Tag' ≠ Tag: HALT Decryption\n• Raise InvalidTag Exception\n• Zero plaintext is leaked\n• Tamper proof mathematically", 'shield', 13.3, 2.4, 5.6, FILL_GREEN),
    ]
    for title, desc, itype, x, y, w, fcol in td_cards:
        draw_white_card(ax, x, y, w, 2.65, bg='#FFFFFF', border=BORDER_DARK, lw=1.4, radius=0.02, shadow=False)
        draw_schematic_icon(ax, x + 0.5, y + 2.05, icon_type=itype, size=0.28, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 0.95, y + 2.08, title, ha='left', va='center', color=BORDER_DARK, fontsize=13.5, fontweight='bold')
        ax.text(x + 0.25, y + 0.95, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=12.2, linespacing=1.3)

    # Formula Box
    draw_white_card(ax, 0.8, 0.5, 18.4, 1.25, bg='#F8FAFC', border=BORDER_DARK, lw=1.6, radius=0.02, shadow=False)
    ax.text(10.0, 1.12, "CTR Stream Cipher: C_i = P_i XOR AES_K(J_0 + i)", 
            ha='center', va='center', color=BORDER_DARK, fontsize=13, fontweight='bold', fontfamily='monospace')
    ax.text(10.0, 0.78, "Galois Auth Tag: Tag = GHASH_H(AAD || C) XOR AES_K(J_0) in GF(2^128)", 
            ha='center', va='center', color='#1E3A8A', fontsize=13, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '03_module3_authenticated_encryption_white.png')
    plt.savefig(path, bbox_inches='tight', dpi=220)
    plt.close()
    print(f"Generated {path} with large 12-14pt fonts")

# ==============================================================================
# MODULE 4 WHITE SCHEMATIC (SIZE 12-14 TEXT)
# ==============================================================================
def draw_module4_white():
    fig, ax = plt.subplots(figsize=(20.0, 13.0), dpi=220)
    ax.set_xlim(0, 20.0)
    ax.set_ylim(0, 13.0)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    draw_white_card(ax, 0.8, 11.4, 18.4, 1.25, bg='#B45309', border=BORDER_DARK, lw=2.2, radius=0.04, shadow=True)
    draw_schematic_icon(ax, 1.6, 12.02, icon_type='key', size=0.42, fill_color=FILL_AMBER, border_color='#FFFFFF')
    ax.text(2.3, 12.15, "MODULE 4: 2-of-2 Ephemeral Key Sharding & Cryptographic Self-Destruction", 
            va='center', color='#FFFFFF', fontsize=17, fontweight='bold')
    ax.text(2.3, 11.75, "Information-Theoretic Key Splitting | URL Hash Isolation | In-Memory RAM Stream | Memory Zeroization", 
            va='center', color='#FDE68A', fontsize=13)
    draw_schematic_pill(ax, 15.3, 11.78, "UNIT 2 & 4: SHARDING", bg='#FEF3C7', border='#FFFFFF', text_color='#B45309', fs=12)

    # Sharding
    draw_white_card(ax, 0.8, 6.2, 5.0, 4.5, bg='#FFFFFF', border=BORDER_DARK, lw=1.8, radius=0.03, shadow=True)
    draw_schematic_icon(ax, 1.5, 9.85, icon_type='chip', size=0.34, fill_color=FILL_BLUE, border_color=BORDER_DARK)
    ax.text(2.1, 9.88, "1. 256-bit DEK Minting", va='center', color=BORDER_DARK, fontsize=14, fontweight='bold')
    ax.text(1.1, 7.85, "• 256-bit DEK from Module 3 (AES-GCM)\n• Split via 2-of-2 bitwise XOR:\n  Shard A = CSPRNG(256 bits)\n  Shard B = DEK ⊕ Shard A\n• Information-Theoretic Security\n• Both shards required for decrypt", 
            ha='left', va='center', color=TEXT_SECONDARY, fontsize=12.5, linespacing=1.35)

    # Shard A
    draw_white_card(ax, 6.3, 8.55, 6.4, 2.15, bg='#F0FDFA', border=BORDER_DARK, lw=1.6, radius=0.02, shadow=False)
    draw_schematic_icon(ax, 6.9, 9.85, icon_type='key', size=0.30, fill_color=FILL_CYAN, border_color=BORDER_DARK)
    ax.text(7.45, 9.88, "Shard A (Client URL Fragment)", va='center', color=STROKE_CYAN, fontsize=13.5, fontweight='bold')
    ax.text(6.65, 9.15, "• Placed in URL anchor: `/view/<id>#key=ShardA`\n• RFC 3986: Web server NEVER sees URL fragment\n• Server operates in zero-knowledge state", ha='left', va='center', color=TEXT_SECONDARY, fontsize=12, linespacing=1.3)

    # Shard B
    draw_white_card(ax, 6.3, 6.2, 6.4, 2.15, bg='#FEF2F2', border=BORDER_DARK, lw=1.6, radius=0.02, shadow=False)
    draw_schematic_icon(ax, 6.9, 7.5, icon_type='clock', size=0.30, fill_color=FILL_RED, border_color=BORDER_DARK)
    ax.text(7.45, 7.52, "Shard B (Server Repository)", va='center', color=STROKE_RED, fontsize=13.5, fontweight='bold')
    ax.text(6.65, 6.8, "• Stored in SQLite with strict TTL countdown\n• Armed for automated memory zeroization\n• Wiped with 0x00 null bytes on expiry/read", ha='left', va='center', color=TEXT_SECONDARY, fontsize=12, linespacing=1.3)

    # Recombination & Self Destruct
    draw_white_card(ax, 13.2, 6.2, 6.0, 4.5, bg='#FFFFFF', border=BORDER_DARK, lw=1.8, radius=0.03, shadow=True)
    draw_schematic_icon(ax, 13.9, 9.85, icon_type='check', size=0.32, fill_color=FILL_GREEN, border_color=BORDER_DARK)
    ax.text(14.45, 9.88, "2. Recipient RAM Recombination", va='center', color=STROKE_GREEN, fontsize=13.8, fontweight='bold')
    ax.text(13.5, 8.8, "• DEK = Shard_A ⊕ Shard_B in browser\n• Decrypted strictly in volatile RAM\n• Streamed to HTML5 canvas memory blob\n• Zero plaintext bytes written to disk", ha='left', va='center', color=TEXT_SECONDARY, fontsize=12.2, linespacing=1.3)
    
    draw_schematic_icon(ax, 13.9, 7.3, icon_type='fire', size=0.32, fill_color=FILL_RED, border_color=BORDER_DARK)
    ax.text(14.45, 7.32, "3. Zeroization Self-Destruct", va='center', color='#991B1B', fontsize=13.8, fontweight='bold')
    ax.text(13.5, 6.45, "• TTL expires / Burn-on-Read triggers:\n• Shard B overwritten with 0x00 null bytes\n• Permanent cryptographic destruction", ha='left', va='center', color=TEXT_SECONDARY, fontsize=12.2, linespacing=1.3)

    # Connectors
    ax.annotate('', xy=(6.2, 9.6), xytext=(5.8, 8.8), arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.6))
    ax.annotate('', xy=(6.2, 7.3), xytext=(5.8, 8.2), arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.6))
    ax.annotate('', xy=(13.1, 9.2), xytext=(12.7, 9.6), arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.6))
    ax.annotate('', xy=(13.1, 7.5), xytext=(12.7, 7.3), arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.6))

    # Shannon Entropy Box
    draw_white_card(ax, 0.8, 2.1, 18.4, 3.5, bg='#F8FAFC', border=BORDER_DARK, lw=1.8, radius=0.03, shadow=True)
    draw_schematic_icon(ax, 1.6, 4.85, icon_type='lock', size=0.34, fill_color=FILL_AMBER, border_color=BORDER_DARK)
    ax.text(2.2, 4.85, "Claude Shannon's Information-Theoretic Perfect Secrecy Guarantee", va='center', color=BORDER_DARK, fontsize=15, fontweight='bold')
    ax.text(1.2, 3.3, "• When Shard B is zeroized, the uncertainty of DEK given Shard A is identical to uniform distribution over 2^256 keys.\n• Possession of Shard A + Ciphertext leaves exactly 256 bits of unknown entropy in the keyspace.\n• Brute force complexity requires 1.1579 x 10^77 computations (Mathematically Impossible for any adversary).\n• Guarantees Perfect Forward Secrecy: Compromising the server or token later yields zero plaintext information.", 
            ha='left', va='center', color=TEXT_SECONDARY, fontsize=12.5, linespacing=1.4)

    # Formula Box
    draw_white_card(ax, 0.8, 0.5, 18.4, 1.25, bg='#F8FAFC', border=BORDER_DARK, lw=1.6, radius=0.02, shadow=False)
    ax.text(10.0, 1.12, "2-of-2 Secret Sharding: S_1 = CSPRNG(256) ; S_2 = DEK XOR S_1 ; DEK = S_1 XOR S_2", 
            ha='center', va='center', color=BORDER_DARK, fontsize=13, fontweight='bold', fontfamily='monospace')
    ax.text(10.0, 0.78, "Shannon Perfect Secrecy: H(DEK | S_1, S_2=0x00) = H(DEK) = 256 bits (Entropy Wall)", 
            ha='center', va='center', color='#B45309', fontsize=13, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '04_module4_ephemeral_split_key_white.png')
    plt.savefig(path, bbox_inches='tight', dpi=220)
    plt.close()
    print(f"Generated {path} with large 12-14pt fonts")

# ==============================================================================
# MODULE 5 WHITE SCHEMATIC (SIZE 12-14 TEXT)
# ==============================================================================
def draw_module5_white():
    fig, ax = plt.subplots(figsize=(20.0, 13.0), dpi=220)
    ax.set_xlim(0, 20.0)
    ax.set_ylim(0, 13.0)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    draw_white_card(ax, 0.8, 11.4, 18.4, 1.25, bg='#5B21B6', border=BORDER_DARK, lw=2.2, radius=0.04, shadow=True)
    draw_schematic_icon(ax, 1.6, 12.02, icon_type='chain', size=0.42, fill_color=FILL_PURPLE, border_color='#FFFFFF')
    ax.text(2.3, 12.15, "MODULE 5: Tamper-Evident SHA-256 Hash-Chain Audit Ledger & Dashboard", 
            va='center', color='#FFFFFF', fontsize=17, fontweight='bold')
    ax.text(2.3, 11.75, "Chained Merkle-Damgard Blocks | Genesis Anchor | Traversal Verification | Intrusion Pinpointing", 
            va='center', color='#DDD6FE', fontsize=13)
    draw_schematic_pill(ax, 15.5, 11.78, "UNIT 3: HASH CHAIN", bg='#EDE9FE', border='#FFFFFF', text_color='#5B21B6', fs=12)

    chain_blocks = [
        ("Genesis Block #0", "Prev: 0000...0000\nEvent: LEDGER_INIT\nHash: e7c22ffe18...\nStatus: Immutable Anchor\nBase Cryptographic Seed", 'database', 0.8, 6.9, 4.25, FILL_GRAY),
        ("Audit Block #1", "Prev: e7c22ffe18...\nEvent: METADATA_SCAN\nHash: 84a9f3b17c...\nStatus: Linked Verified\nGPS DMS Profiled", 'radar', 5.45, 6.9, 4.35, FILL_RED),
        ("Audit Block #2", "Prev: 84a9f3b17c...\nEvent: AES_ENCRYPTED\nHash: 51bc29fa41...\nStatus: Linked Verified\nCiphertext Vaulted", 'lock', 10.15, 6.9, 4.35, FILL_BLUE),
        ("Audit Block #3", "Prev: 51bc29fa41...\nEvent: KEY_SHREDDED\nHash: 9f03b211dc...\nStatus: Linked Verified\nServer Key Wiped to 0x00", 'fire', 14.85, 6.9, 4.35, FILL_PURPLE),
    ]
    for title, desc, itype, x, y, w, fcol in chain_blocks:
        draw_white_card(ax, x, y, w, 4.0, bg='#FFFFFF', border=BORDER_DARK, lw=1.6, radius=0.03, shadow=True)
        draw_schematic_icon(ax, x + 0.6, y + 3.25, icon_type=itype, size=0.34, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 1.15, y + 3.28, title, ha='left', va='center', color=BORDER_DARK, fontsize=14, fontweight='bold')
        ax.text(x + 0.25, y + 1.6, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=12, linespacing=1.35, fontfamily='monospace')
        if x < 14.0:
            ax.annotate('', xy=(x + w + 0.32, y + 2.0), xytext=(x + w + 0.05, y + 2.0),
                        arrowprops=dict(arrowstyle="->", color=BORDER_DARK, lw=2.8))

    # Verification Traversal Section
    draw_white_card(ax, 0.8, 2.1, 18.4, 4.2, bg='#F0FDF4', border=BORDER_DARK, lw=1.8, radius=0.03, shadow=True)
    draw_schematic_icon(ax, 1.6, 5.5, icon_type='check', size=0.34, fill_color=FILL_GREEN, border_color=BORDER_DARK)
    ax.text(2.2, 5.5, "Full Mathematical Ledger Integrity Verification Algorithm", va='center', color='#15803D', fontsize=15, fontweight='bold')

    v_cards = [
        ("Step 1: Pointer Continuity", "• Verify b[i].prev_hash == b[i-1].block_hash\n• Strict linear chronological chaining\n• Prevents block deletion or insertion\n• Continuous hash-pointer linking", 'chain', 1.1, 2.4, 5.6, FILL_PURPLE),
        ("Step 2: Hash Recomputation", "• Recompute SHA-256(i || prev || event || T)\n• Evaluates cryptographic Merkle-Damgard\n• Matches recomputed digest vs stored hash\n• Verifies zero tampering in payloads", 'chip', 7.15, 2.4, 5.7, FILL_BLUE),
        ("Step 3: Intrusion Pinpoint", "• If mismatch detected: HALT immediately\n• Flag INTEGRITY_VIOLATION at Block #k\n• Instant mathematical breach localization\n• Non-repudiable forensic proof", 'fire', 13.3, 2.4, 5.6, FILL_RED),
    ]
    for title, desc, itype, x, y, w, fcol in v_cards:
        draw_white_card(ax, x, y, w, 2.65, bg='#FFFFFF', border=BORDER_DARK, lw=1.4, radius=0.02, shadow=False)
        draw_schematic_icon(ax, x + 0.5, y + 2.05, icon_type=itype, size=0.28, fill_color=fcol, border_color=BORDER_DARK)
        ax.text(x + 0.95, y + 2.08, title, ha='left', va='center', color=BORDER_DARK, fontsize=13.5, fontweight='bold')
        ax.text(x + 0.25, y + 0.95, desc, ha='left', va='center', color=TEXT_SECONDARY, fontsize=12.2, linespacing=1.3)

    # Formula Box
    draw_white_card(ax, 0.8, 0.5, 18.4, 1.25, bg='#F8FAFC', border=BORDER_DARK, lw=1.6, radius=0.02, shadow=False)
    ax.text(10.0, 1.12, "Chained Block Hash: H_i = SHA-256( i || H_{i-1} || Event_Type || Event_Data || Timestamp )", 
            ha='center', va='center', color=BORDER_DARK, fontsize=13, fontweight='bold', fontfamily='monospace')
    ax.text(10.0, 0.78, "Tamper Detection Rule: If H_i' != Stored_H_i -> ALERT: Intrusion Pinpointed at Block #i", 
            ha='center', va='center', color='#5B21B6', fontsize=13, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '05_module5_hash_chain_audit_white.png')
    plt.savefig(path, bbox_inches='tight', dpi=220)
    plt.close()
    print(f"Generated {path} with large 12-14pt fonts")

if __name__ == '__main__':
    draw_master_architecture_white()
    draw_module1_white()
    draw_module2_white()
    draw_module3_white()
    draw_module4_white()
    draw_module5_white()
    print("ALL 6 HIGH-LEGIBILITY WHITE SCHEMATIC DIAGRAMS GENERATED SUCCESSFULLY!")
