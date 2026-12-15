import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

os.makedirs('diagrams', exist_ok=True)

# Colors
BG_CANVAS      = '#070A11'
CARD_BG        = '#0F172A'
CARD_BG_ELEV   = '#142036'
BORDER_MUTED   = '#1E293B'

AMBER_ACCENT   = '#F59E0B'
AMBER_BG       = '#271B07'
CYAN_ACCENT    = '#06B6D4'
CYAN_BG        = '#08252E'
GREEN_ACCENT   = '#10B981'
GREEN_BG       = '#09291E'
PURPLE_ACCENT  = '#8B5CF6'
PURPLE_BG      = '#1E1535'
RED_ACCENT     = '#EF4444'
RED_BG         = '#2B0E12'
BLUE_ACCENT    = '#3B82F6'
BLUE_BG        = '#0E1F3B'

CYAN_NEON      = CYAN_ACCENT
AMBER_GLOW     = AMBER_ACCENT
GREEN_NEON     = GREEN_ACCENT
RED_NEON       = RED_ACCENT
PURPLE_NEON    = PURPLE_ACCENT
BLUE_NEON      = BLUE_ACCENT

TEXT_TITLE     = '#F8FAFC'
TEXT_BODY      = '#94A3B8'
TEXT_HIGHLIGHT = '#E2E8F0'

def draw_card(ax, x, y, w, h, bg=CARD_BG, border=BORDER_MUTED, lw=1.5, radius=0.03, glow=None):
    if glow:
        glow_box = patches.FancyBboxPatch(
            (x - 0.04, y - 0.04), w + 0.08, h + 0.08,
            boxstyle=f"round,pad=0,rounding_size={radius*1.2}",
            facecolor='none', edgecolor=glow, linewidth=2.5, alpha=0.35, zorder=1
        )
        ax.add_patch(glow_box)
    card = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=bg, edgecolor=border, linewidth=lw, zorder=2
    )
    ax.add_patch(card)
    return card

def draw_pill(ax, x, y, text, bg=AMBER_BG, border=AMBER_ACCENT, text_color=AMBER_ACCENT, fs=7.5):
    w = len(text) * 0.072 + 0.35
    h = 0.30
    pill = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size=0.14",
        facecolor=bg, edgecolor=border, linewidth=1.2, zorder=4
    )
    ax.add_patch(pill)
    ax.text(x + w/2, y + h/2, text, ha='center', va='center', color=text_color,
            fontsize=fs, fontweight='bold', zorder=5)
    return w

def draw_icon(ax, cx, cy, icon_type='shield', size=0.32, color=AMBER_ACCENT, bg='#1E293B'):
    circle = patches.Circle((cx, cy), size, facecolor=bg, edgecolor=color, linewidth=1.5, zorder=3)
    ax.add_patch(circle)
    r = size * 0.55

    if icon_type == 'shield':
        pts = [[cx - r, cy + r*0.6], [cx + r, cy + r*0.6], [cx + r*0.8, cy - r*0.2], [cx, cy - r], [cx - r*0.8, cy - r*0.2]]
        ax.add_patch(patches.Polygon(pts, closed=True, facecolor=color, zorder=4))
        ax.add_patch(patches.Circle((cx, cy + r*0.1), r*0.25, facecolor=bg, zorder=5))

    elif icon_type == 'lock':
        ax.add_patch(patches.Rectangle((cx - r*0.65, cy - r*0.65), r*1.3, r*0.95, facecolor=color, zorder=4))
        ax.add_patch(patches.Arc((cx, cy + r*0.3), r*0.85, r*1.0, angle=0, theta1=0, theta2=180, color=color, lw=2.4, zorder=4))
        ax.add_patch(patches.Circle((cx, cy - r*0.15), r*0.18, facecolor=bg, zorder=5))

    elif icon_type == 'key':
        ax.add_patch(patches.Circle((cx - r*0.35, cy), r*0.42, facecolor='none', edgecolor=color, lw=2.0, zorder=4))
        ax.plot([cx + r*0.05, cx + r*0.9], [cy, cy], color=color, lw=2.2, zorder=4)
        ax.plot([cx + r*0.6, cx + r*0.6], [cy, cy - r*0.35], color=color, lw=2.0, zorder=4)
        ax.plot([cx + r*0.85, cx + r*0.85], [cy, cy - r*0.35], color=color, lw=2.0, zorder=4)

    elif icon_type == 'radar':
        ax.add_patch(patches.Circle((cx, cy), r*0.85, facecolor='none', edgecolor=color, lw=1.2, zorder=4))
        ax.add_patch(patches.Circle((cx, cy), r*0.45, facecolor='none', edgecolor=color, lw=1.2, zorder=4))
        ax.plot([cx - r, cx + r], [cy, cy], color=color, lw=1.2, zorder=4)
        ax.plot([cx, cx], [cy - r, cy + r], color=color, lw=1.2, zorder=4)
        ax.add_patch(patches.Circle((cx + r*0.35, cy + r*0.35), r*0.15, facecolor=RED_ACCENT, zorder=5))

    elif icon_type == 'chip':
        ax.add_patch(patches.Rectangle((cx - r*0.6, cy - r*0.6), r*1.2, r*1.2, facecolor=color, zorder=4))
        ax.add_patch(patches.Rectangle((cx - r*0.35, cy - r*0.35), r*0.7, r*0.7, facecolor=bg, zorder=5))
        for off in [-r*0.35, 0, r*0.35]:
            ax.plot([cx + off, cx + off], [cy + r*0.6, cy + r*0.95], color=color, lw=1.5, zorder=3)
            ax.plot([cx + off, cx + off], [cy - r*0.6, cy - r*0.95], color=color, lw=1.5, zorder=3)
            ax.plot([cx + r*0.6, cx + r*0.95], [cy + off, cy + off], color=color, lw=1.5, zorder=3)
            ax.plot([cx - r*0.6, cx - r*0.95], [cy + off, cy + off], color=color, lw=1.5, zorder=3)

    elif icon_type == 'chain':
        ax.add_patch(patches.Ellipse((cx - r*0.3, cy), r*0.9, r*0.5, angle=35, facecolor='none', edgecolor=color, lw=2.2, zorder=4))
        ax.add_patch(patches.Ellipse((cx + r*0.3, cy), r*0.9, r*0.5, angle=35, facecolor='none', edgecolor=color, lw=2.2, zorder=4))

    elif icon_type == 'fire':
        pts = [[cx, cy + r*0.9], [cx + r*0.6, cy + r*0.2], [cx + r*0.7, cy - r*0.6], [cx + r*0.3, cy - r*0.9],
               [cx, cy - r*0.4], [cx - r*0.3, cy - r*0.9], [cx - r*0.7, cy - r*0.6], [cx - r*0.6, cy + r*0.2]]
        ax.add_patch(patches.Polygon(pts, closed=True, facecolor=color, zorder=4))
        ax.add_patch(patches.Circle((cx, cy - r*0.3), r*0.25, facecolor='#FEF08A', zorder=5))

    elif icon_type == 'database':
        for dy in [r*0.4, 0, -r*0.4]:
            ax.add_patch(patches.Ellipse((cx, cy + dy), r*1.3, r*0.45, facecolor=color, edgecolor=bg, lw=1.2, zorder=4))

    elif icon_type == 'clock':
        ax.add_patch(patches.Circle((cx, cy), r*0.85, facecolor='none', edgecolor=color, lw=2.0, zorder=4))
        ax.plot([cx, cx], [cy, cy + r*0.5], color=color, lw=2.0, zorder=5)
        ax.plot([cx, cx + r*0.4], [cy, cy], color=color, lw=1.8, zorder=5)

    elif icon_type == 'check':
        ax.add_patch(patches.Circle((cx, cy), r*0.8, facecolor=color, zorder=4))
        ax.plot([cx - r*0.4, cx - r*0.1, cx + r*0.45], [cy, cy - r*0.3, cy + r*0.35],
                color=bg, lw=2.5, solid_capstyle='round', zorder=5)

# ==============================================================================
# DIAGRAM 0: MASTER ARCHITECTURE
# ==============================================================================
def draw_master_architecture():
    fig, ax = plt.subplots(figsize=(19, 13), dpi=230)
    ax.set_xlim(0, 19)
    ax.set_ylim(0, 13)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    # Master Header
    draw_card(ax, 0.6, 11.8, 17.8, 0.95, bg='#0D1526', border='#1E3A8A', lw=2, radius=0.04, glow=CYAN_NEON)
    draw_icon(ax, 1.2, 12.28, icon_type='shield', size=0.32, color=AMBER_ACCENT, bg='#1F2937')
    ax.text(1.7, 12.38, "PRIVACYLENS // ADVANCED CRYPTOGRAPHIC MEDIA DEFENSE ARCHITECTURE", 
            ha='left', va='center', color=TEXT_TITLE, fontsize=15, fontweight='bold')
    ax.text(1.7, 12.05, "Multi-Tier Zero-Trust Pipeline: Deterministic Sanitization | TAAC Cascade | 2-of-2 Ephemeral Sharding | SHA-256 Ledger", 
            ha='left', va='center', color=CYAN_ACCENT, fontsize=9.5)
    draw_pill(ax, 16.5, 12.12, "FIPS 197 / NIST AEAD", bg=CYAN_BG, border=CYAN_NEON, text_color=CYAN_NEON, fs=7.5)

    # TIER 1: Presentation
    draw_card(ax, 0.6, 9.4, 17.8, 2.1, bg=CARD_BG, border='#1E293B', lw=1.5, radius=0.03)
    draw_card(ax, 0.6, 10.9, 17.8, 0.55, bg='#132038', border='#2563EB', lw=1.2, radius=0.02)
    draw_icon(ax, 1.1, 11.18, icon_type='radar', size=0.22, color=CYAN_ACCENT, bg='#1E293B')
    ax.text(1.5, 11.18, "TIER 1: Client Presentation Tier — Glassmorphism Web Workspaces", 
            va='center', color=TEXT_TITLE, fontsize=11, fontweight='bold')

    ui_cards = [
        ("Identity & Vault", "RSA-2048 Minting\nPBKDF2-SHA256", 'lock', 0.8, 9.55, 2.6, BLUE_ACCENT),
        ("Metadata Profiler", "Binary EXIF Scanner\nGPS Threat HUD (0-100)", 'radar', 3.7, 9.55, 2.6, RED_ACCENT),
        ("Sanitize Studio", "3-Stage Visual Pipeline\nTransposition Matrix", 'chip', 6.6, 9.55, 2.6, GREEN_ACCENT),
        ("Encrypt & Split-Key", "AES-256-GCM AEAD\n2-of-2 Split Sharding", 'key', 9.5, 9.55, 2.6, AMBER_ACCENT),
        ("Recipient Viewer", "In-Memory RAM Decrypt\nLive Countdown Timer", 'clock', 12.4, 9.55, 2.6, CYAN_ACCENT),
        ("Attack Lab", "Bit-Flip / Tamper Lab\nZeroized Entropy Test", 'fire', 15.3, 9.55, 2.8, PURPLE_ACCENT),
    ]
    for title, desc, itype, x, y, w, col in ui_cards:
        draw_card(ax, x, y, w, 1.15, bg=CARD_BG_ELEV, border=BORDER_MUTED, lw=1.2, radius=0.02)
        draw_icon(ax, x + 0.35, y + 0.58, icon_type=itype, size=0.22, color=col, bg='#1E293B')
        ax.text(x + 0.7, y + 0.8, title, ha='left', va='center', color=col, fontsize=9.5, fontweight='bold')
        ax.text(x + 0.7, y + 0.38, desc, ha='left', va='center', color=TEXT_BODY, fontsize=8, linespacing=1.2)

    # Connector 1 -> 2
    ax.annotate('', xy=(9.5, 9.0), xytext=(9.5, 9.4), arrowprops=dict(arrowstyle="<->", color=CYAN_NEON, lw=2.2))
    ax.text(9.7, 9.2, "RESTful JSON APIs & Ephemeral In-Memory Streaming", color=CYAN_ACCENT, fontsize=8.5, fontweight='semibold')

    # TIER 2: Engine Pillars
    draw_card(ax, 0.6, 5.8, 17.8, 3.1, bg=CARD_BG, border='#1E293B', lw=1.5, radius=0.03)
    draw_card(ax, 0.6, 8.35, 17.8, 0.55, bg='#112D32', border='#0D9488', lw=1.2, radius=0.02)
    draw_icon(ax, 1.1, 8.62, icon_type='chip', size=0.22, color=GREEN_ACCENT, bg='#1E293B')
    ax.text(1.5, 8.62, "TIER 2: Core Cryptographic Engine & Modular Pipelines", 
            va='center', color=TEXT_TITLE, fontsize=11, fontweight='bold')

    engine_cards = [
        ("MODULE 1\nMetadata Profiler", "• Binary IFD/EXIF Parser\n• GPS Decimal Derivation\n• Threat Score (0-100)\n• RSA-OAEP Owner Vault", 'radar', 0.8, 5.95, 3.2, RED_ACCENT, RED_BG),
        ("MODULE 2\nSanitization Matrix", "• APP1 Segment Scrubbing\n• 2D Block Permutation\n• Anti-Stego Normalization\n• pHash & SSIM Attestation", 'shield', 4.3, 5.95, 3.2, GREEN_ACCENT, GREEN_BG),
        ("MODULE 3\nAuthenticated Cipher", "• AES-256 in GCM Mode\n• 96-bit Nonce Generation\n• 128-bit Galois GHASH\n• GF(2^128) Math Integrity", 'lock', 7.8, 5.95, 3.2, BLUE_ACCENT, BLUE_BG),
        ("MODULE 4\nEphemeral Split-Key", "• 2-of-2 Secret Sharding\n• DEK = K_tok XOR K_srv\n• Shannon Perfect Secrecy\n• Memory Zeroization Shred", 'key', 11.3, 5.95, 3.2, AMBER_ACCENT, AMBER_BG),
        ("MODULE 5\nHash-Chain Ledger", "• SHA-256 Block Chaining\n• H_i = SHA256(i || H_prev)\n• Traversal Verification\n• Intrusion Pinpointing", 'chain', 14.8, 5.95, 3.3, PURPLE_ACCENT, PURPLE_BG),
    ]
    for title, desc, itype, x, y, w, col, bgcol in engine_cards:
        draw_card(ax, x, y, w, 2.2, bg=bgcol, border=col, lw=1.4, radius=0.02)
        draw_icon(ax, x + 0.4, y + 1.75, icon_type=itype, size=0.24, color=col, bg='#1E293B')
        ax.text(x + 0.8, y + 1.75, title, ha='left', va='center', color=col, fontsize=9.2, fontweight='bold')
        ax.text(x + 0.2, y + 0.85, desc, ha='left', va='center', color=TEXT_HIGHLIGHT, fontsize=8.2, linespacing=1.28)

    # Connector 2 -> 3
    ax.annotate('', xy=(9.5, 5.4), xytext=(9.5, 5.8), arrowprops=dict(arrowstyle="<->", color=AMBER_ACCENT, lw=2.2))
    ax.text(9.7, 5.6, "2-of-2 Key Sharding & Ephemeral Distribution Bus", color=AMBER_ACCENT, fontsize=8.5, fontweight='semibold')

    # TIER 3: Lifecycle
    draw_card(ax, 0.6, 2.7, 17.8, 2.6, bg=CARD_BG, border='#1E293B', lw=1.5, radius=0.03)
    draw_card(ax, 0.6, 4.75, 17.8, 0.55, bg='#291B0B', border='#D97706', lw=1.2, radius=0.02)
    draw_icon(ax, 1.1, 5.02, icon_type='clock', size=0.22, color=AMBER_ACCENT, bg='#1E293B')
    ax.text(1.5, 5.02, "TIER 3: Cryptographic Protocol Operations & Self-Destruction Lifecycle", 
            va='center', color=TEXT_TITLE, fontsize=11, fontweight='bold')

    p_steps = [
        ("1. Key Ingestion", "CSPRNG 256-bit DEK\nEncrypt Raster Payload", 'chip', 0.8, 2.9, 2.5),
        ("2. XOR Sharding", "Shard A: K_token (URL)\nShard B: K_server (TTL)", 'key', 3.6, 2.9, 2.7),
        ("3. Ephemeral Link", "URL Hash Isolation\nServer blind to Shard A", 'lock', 6.6, 2.9, 2.8),
        ("4. RAM Decrypt", "K_tok XOR K_srv = DEK\nStream to Canvas Blob", 'check', 9.7, 2.9, 2.8),
        ("5. Zeroization", "TTL Expiry / Burn Trigger\nShard B Wiped to 0x00", 'fire', 12.8, 2.9, 2.7),
        ("6. Entropy Wall", "2^256 Keyspace\nDecryption Denied", 'shield', 15.8, 2.9, 2.4),
    ]
    for i, (title, desc, itype, x, y, w) in enumerate(p_steps):
        draw_card(ax, x, y, w, 1.65, bg=CARD_BG_ELEV, border=BORDER_MUTED, lw=1.2, radius=0.02)
        draw_icon(ax, x + 0.35, y + 1.25, icon_type=itype, size=0.22, color=AMBER_ACCENT, bg='#1E293B')
        ax.text(x + 0.7, y + 1.25, title, ha='left', va='center', color=AMBER_ACCENT, fontsize=8.8, fontweight='bold')
        ax.text(x + 0.2, y + 0.6, desc, ha='left', va='center', color=TEXT_BODY, fontsize=8, linespacing=1.2)
        if i < len(p_steps) - 1:
            ax.annotate('', xy=(x + w + 0.18, y + 0.8), xytext=(x + w + 0.02, y + 0.8),
                        arrowprops=dict(arrowstyle="->", color=AMBER_ACCENT, lw=2.0))

    # Connector 3 -> 4
    ax.annotate('', xy=(9.5, 2.3), xytext=(9.5, 2.7), arrowprops=dict(arrowstyle="<->", color=PURPLE_ACCENT, lw=2.2))

    # TIER 4: Persistence
    draw_card(ax, 0.6, 0.4, 17.8, 1.8, bg=CARD_BG, border='#1E293B', lw=1.5, radius=0.03)
    draw_card(ax, 0.6, 1.65, 17.8, 0.55, bg='#221535', border='#7C3AED', lw=1.2, radius=0.02)
    draw_icon(ax, 1.1, 1.92, icon_type='database', size=0.22, color=PURPLE_ACCENT, bg='#1E293B')
    ax.text(1.5, 1.92, "TIER 4: Persistence, Vault Storage & Cryptographic Ledger", 
            va='center', color=TEXT_TITLE, fontsize=11, fontweight='bold')

    db_items = [
        ("SQLite Database (privacylens.db)", "Tables: users, media_records, ephemeral_tokens, audit_ledger\nMaintains relational metadata and active state indexes", 'database', 0.8, 0.55, 5.4),
        ("Encrypted Media Vault (/vault/)", "AES-256-GCM Binary Ciphertext Storage (enc_*.bin)\nIsolated from raw images with zero-exposure policy", 'lock', 6.5, 0.55, 5.5),
        ("Owner RSA Provenance Vault", "Asymmetrically sealed metadata archives (RSA-OAEP-2048)\nAccessible strictly via Owner Private Key for forensic audit", 'shield', 12.3, 0.55, 5.8),
    ]
    for title, desc, itype, x, y, w in db_items:
        draw_card(ax, x, y, w, 0.95, bg=CARD_BG_ELEV, border=BORDER_MUTED, lw=1.2, radius=0.02)
        draw_icon(ax, x + 0.35, y + 0.48, icon_type=itype, size=0.22, color=PURPLE_ACCENT, bg='#1E293B')
        ax.text(x + 0.7, y + 0.68, title, ha='left', va='center', color=TEXT_TITLE, fontsize=8.8, fontweight='bold')
        ax.text(x + 0.7, y + 0.3, desc, ha='left', va='center', color=TEXT_BODY, fontsize=7.8)

    plt.tight_layout()
    path = os.path.join('diagrams', '00_complete_architecture_workflow.png')
    plt.savefig(path, bbox_inches='tight', dpi=230)
    plt.close()
    print(f"Generated {path}")

# ==============================================================================
# DIAGRAM 1: MODULE 1 (Metadata Profiler & Dual Vault)
# ==============================================================================
def draw_module1():
    fig, ax = plt.subplots(figsize=(15, 8.5), dpi=230)
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 8.5)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    # Title Banner
    draw_card(ax, 0.6, 7.35, 13.8, 0.8, bg=RED_BG, border=RED_ACCENT, lw=2, radius=0.04, glow=RED_ACCENT)
    draw_icon(ax, 1.2, 7.75, icon_type='radar', size=0.28, color=RED_ACCENT, bg='#1E293B')
    ax.text(1.7, 7.82, "MODULE 1: Metadata Profiler, Threat Engine & Dual-Vault Generator", 
            va='center', color=TEXT_TITLE, fontsize=13, fontweight='bold')
    ax.text(1.7, 7.55, "Binary EXIF Ingestion | GPS Rational Conversion | Threat Scoring | Asymmetric RSA-OAEP Vault", 
            va='center', color=RED_ACCENT, fontsize=8.8)
    draw_pill(ax, 12.8, 7.58, "UNIT 2: RSA-OAEP", bg=RED_BG, border=RED_ACCENT, text_color=RED_ACCENT)

    # 4 Sequential Steps
    steps = [
        ("1. Media Ingestion", "Upload JPEG/PNG\nBinary stream read\nHeader segment scan", 'chip', 0.6, 4.6, 2.9),
        ("2. Binary EXIF Scan", "Parse APP1 Segment\nExtract GPS, Camera,\nTimestamp & Hardware", 'radar', 3.9, 4.6, 3.1),
        ("3. GPS Decimal Calc", "DMS to Decimal:\nLat/Lon coordinates\nGeofencing detection", 'clock', 7.4, 4.6, 3.1),
        ("4. Threat Profiling", "Risk Score (0-100)\nCritical/High/Med/Low\nVulnerability breakdown", 'fire', 10.9, 4.6, 3.5),
    ]
    for title, desc, itype, x, y, w in steps:
        draw_card(ax, x, y, w, 2.0, bg=CARD_BG, border=RED_ACCENT, lw=1.3, radius=0.03, glow=RED_ACCENT)
        draw_icon(ax, x + 0.4, y + 1.55, icon_type=itype, size=0.24, color=RED_ACCENT, bg='#1E293B')
        ax.text(x + 0.8, y + 1.55, title, ha='left', va='center', color=TEXT_TITLE, fontsize=9.5, fontweight='bold')
        ax.text(x + 0.2, y + 0.75, desc, ha='left', va='center', color=TEXT_BODY, fontsize=8.5, linespacing=1.3)
        if x < 10.0:
            ax.annotate('', xy=(x + w + 0.3, y + 1.0), xytext=(x + w + 0.05, y + 1.0),
                        arrowprops=dict(arrowstyle="->", color=RED_ACCENT, lw=2.2))

    # Dual Split Branches
    ax.annotate('', xy=(12.6, 3.8), xytext=(12.6, 4.6), arrowprops=dict(arrowstyle="->", color=RED_ACCENT, lw=2.2))
    ax.annotate('', xy=(4.2, 3.8), xytext=(12.6, 4.6), arrowprops=dict(arrowstyle="->", color=RED_ACCENT, lw=2.2))

    # Branch A
    draw_card(ax, 0.6, 1.4, 6.4, 2.3, bg=GREEN_BG, border=GREEN_ACCENT, lw=1.5, radius=0.03)
    draw_icon(ax, 1.2, 3.2, icon_type='check', size=0.25, color=GREEN_ACCENT, bg='#1E293B')
    ax.text(1.6, 3.2, "Branch A: Public Sanitization Stream", va='center', color=GREEN_ACCENT, fontsize=10.5, fontweight='bold')
    ax.text(0.9, 2.2, "• Complete EXIF/APP1 stripping\n• Sterilized raster passed to Module 2\n• Zero location or hardware exposure to public", 
            ha='left', va='center', color=TEXT_HIGHLIGHT, fontsize=8.5, linespacing=1.3)

    # Branch B
    draw_card(ax, 7.8, 1.4, 6.6, 2.3, bg=PURPLE_BG, border=PURPLE_ACCENT, lw=1.5, radius=0.03)
    draw_icon(ax, 8.4, 3.2, icon_type='shield', size=0.25, color=PURPLE_ACCENT, bg='#1E293B')
    ax.text(8.8, 3.2, "Branch B: Owner Provenance Cryptovault", va='center', color=PURPLE_ACCENT, fontsize=10.5, fontweight='bold')
    ax.text(8.1, 2.2, "• Envelope Encryption: AES-256-GCM + RSA-OAEP\n• Raw EXIF encrypted with Owner Public Key\n• Forensic proof preserved without public leakage", 
            ha='left', va='center', color=TEXT_HIGHLIGHT, fontsize=8.5, linespacing=1.3)

    # Formula Box
    draw_card(ax, 0.6, 0.35, 13.8, 0.75, bg=CARD_BG, border=BORDER_MUTED, lw=1.2, radius=0.02)
    ax.text(7.5, 0.72, "Cryptographic Formulation: Vault = RSA-OAEP_Pub(K_aes) || AES-GCM_K_aes(EXIF) ; Decimal_GPS = D + M/60 + S/3600", 
            ha='center', va='center', color=AMBER_ACCENT, fontsize=9.2, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '01_module1_metadata_profiler.png')
    plt.savefig(path, bbox_inches='tight', dpi=230)
    plt.close()
    print(f"Generated {path}")

# ==============================================================================
# DIAGRAM 2: MODULE 2 (Sanitization & Transposition)
# ==============================================================================
def draw_module2():
    fig, ax = plt.subplots(figsize=(15, 8.5), dpi=230)
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 8.5)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    draw_card(ax, 0.6, 7.35, 13.8, 0.8, bg=GREEN_BG, border=GREEN_ACCENT, lw=2, radius=0.04, glow=GREEN_ACCENT)
    draw_icon(ax, 1.2, 7.75, icon_type='shield', size=0.28, color=GREEN_ACCENT, bg='#1E293B')
    ax.text(1.7, 7.82, "MODULE 2: Sensitive Metadata Removal & Classical Transposition Pre-processor", 
            va='center', color=TEXT_TITLE, fontsize=13, fontweight='bold')
    ax.text(1.7, 7.55, "Raster Deconstruction | 2D Spatial Block Permutation | Anti-Steganography | pHash Attestation", 
            va='center', color=GREEN_ACCENT, fontsize=8.8)
    draw_pill(ax, 12.8, 7.58, "UNIT 1: TRANSPOSITION", bg=GREEN_BG, border=GREEN_ACCENT, text_color=GREEN_ACCENT)

    steps = [
        ("1. Raster Decoding", "Deconstruct JPEG to\nraw RGB pixel array\nDrop all file headers", 'chip', 0.6, 4.6, 3.1),
        ("2. 2D Transposition", "Syllabus Unit 1:\nKeyed Block Shuffle\n16x16 pixel blocks\nBreaks spatial pattern", 'key', 4.0, 4.6, 3.2),
        ("3. Anti-Stego Scrub", "Bit-depth normalize\nPurge covert LSB\nSterilize data chunks", 'radar', 7.5, 4.6, 3.2),
        ("4. Re-encoding", "Fresh JPEG/PNG raster\nRebuilt clean headers\n0 remaining tags", 'check', 11.0, 4.6, 3.4),
    ]
    for title, desc, itype, x, y, w in steps:
        draw_card(ax, x, y, w, 2.0, bg=CARD_BG, border=GREEN_ACCENT, lw=1.3, radius=0.03, glow=GREEN_ACCENT)
        draw_icon(ax, x + 0.4, y + 1.55, icon_type=itype, size=0.24, color=GREEN_ACCENT, bg='#1E293B')
        ax.text(x + 0.8, y + 1.55, title, ha='left', va='center', color=TEXT_TITLE, fontsize=9.5, fontweight='bold')
        ax.text(x + 0.2, y + 0.75, desc, ha='left', va='center', color=TEXT_BODY, fontsize=8.5, linespacing=1.3)
        if x < 10.0:
            ax.annotate('', xy=(x + w + 0.3, y + 1.0), xytext=(x + w + 0.05, y + 1.0),
                        arrowprops=dict(arrowstyle="->", color=GREEN_ACCENT, lw=2.2))

    # Dual Cards
    draw_card(ax, 0.6, 1.4, 6.6, 2.4, bg=CARD_BG, border=CYAN_ACCENT, lw=1.5, radius=0.03)
    draw_icon(ax, 1.2, 3.25, icon_type='radar', size=0.25, color=CYAN_ACCENT, bg='#1E293B')
    ax.text(1.6, 3.25, "Perceptual Fidelity Check (pHash)", va='center', color=CYAN_ACCENT, fontsize=10.5, fontweight='bold')
    ax.text(0.9, 2.2, "• 64-bit Discrete Cosine Transform (DCT) pHash\n• Hamming Distance: D_H(pHash_orig, pHash_clean) = 0\n• 100% Human visual clarity preserved with 0 leaks", 
            ha='left', va='center', color=TEXT_HIGHLIGHT, fontsize=8.5, linespacing=1.3)

    draw_card(ax, 7.8, 1.4, 6.6, 2.4, bg=CARD_BG, border=AMBER_ACCENT, lw=1.5, radius=0.03)
    draw_icon(ax, 8.4, 3.25, icon_type='check', size=0.25, color=AMBER_ACCENT, bg='#1E293B')
    ax.text(8.8, 3.25, "Cryptographic Integrity Attestation", va='center', color=AMBER_ACCENT, fontsize=10.5, fontweight='bold')
    ax.text(8.1, 2.2, "• SHA-256 before sanitization vs SHA-256 after\n• Mathematical confirmation of binary modification\n• Verification check: Exactly 0 EXIF bytes remain", 
            ha='left', va='center', color=TEXT_HIGHLIGHT, fontsize=8.5, linespacing=1.3)

    # Formula Box
    draw_card(ax, 0.6, 0.35, 13.8, 0.75, bg=CARD_BG, border=BORDER_MUTED, lw=1.2, radius=0.02)
    ax.text(7.5, 0.72, "Mathematical Formulation: pi(x, y) = Permute_Seed(B_k) ; D_H(pHash_A, pHash_B) = sum(bit_A XOR bit_B) == 0", 
            ha='center', va='center', color=CYAN_ACCENT, fontsize=9.2, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '02_module2_sanitization_transposition.png')
    plt.savefig(path, bbox_inches='tight', dpi=230)
    plt.close()
    print(f"Generated {path}")

# ==============================================================================
# DIAGRAM 3: MODULE 3 (AES-GCM Authenticated Encryption)
# ==============================================================================
def draw_module3():
    fig, ax = plt.subplots(figsize=(15, 8.5), dpi=230)
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 8.5)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    draw_card(ax, 0.6, 7.35, 13.8, 0.8, bg=BLUE_BG, border=BLUE_ACCENT, lw=2, radius=0.04, glow=BLUE_ACCENT)
    draw_icon(ax, 1.2, 7.75, icon_type='lock', size=0.28, color=BLUE_ACCENT, bg='#1E293B')
    ax.text(1.7, 7.82, "MODULE 3: Authenticated Media Encryption & Cryptographic Tamper Defense", 
            va='center', color=TEXT_TITLE, fontsize=13, fontweight='bold')
    ax.text(1.7, 7.55, "AES-256-GCM AEAD | 96-bit Nonce | Counter Diffusion | Galois Field GF(2^128) Tag", 
            va='center', color=BLUE_ACCENT, fontsize=8.8)
    draw_pill(ax, 12.8, 7.58, "UNIT 2: AES-GCM", bg=BLUE_BG, border=BLUE_ACCENT, text_color=BLUE_ACCENT)

    flow = [
        ("Sanitized Raster", "Clean payload bytes P\nSterilized raster matrix\nReady for encryption", 'chip', 0.6, 4.6, 3.1),
        ("CSPRNG Minting", "256-bit DEK key\n96-bit Nonce / IV\nos.urandom(32) entropy", 'key', 4.0, 4.6, 3.2),
        ("AES-GCM Core", "Counter Mode Stream:\nC = P XOR AES_K(CTR)\nHigh throughput diffusion", 'lock', 7.5, 4.6, 3.2),
        ("Galois GMAC Tag", "GHASH over GF(2^128)\n128-bit Auth Tag\nIntegrity commitment", 'shield', 11.0, 4.6, 3.4),
    ]
    for title, desc, itype, x, y, w in flow:
        draw_card(ax, x, y, w, 2.0, bg=CARD_BG, border=BLUE_ACCENT, lw=1.3, radius=0.03, glow=BLUE_ACCENT)
        draw_icon(ax, x + 0.4, y + 1.55, icon_type=itype, size=0.24, color=BLUE_ACCENT, bg='#1E293B')
        ax.text(x + 0.8, y + 1.55, title, ha='left', va='center', color=TEXT_TITLE, fontsize=9.5, fontweight='bold')
        ax.text(x + 0.2, y + 0.75, desc, ha='left', va='center', color=TEXT_BODY, fontsize=8.5, linespacing=1.3)
        if x < 10.0:
            ax.annotate('', xy=(x + w + 0.3, y + 1.0), xytext=(x + w + 0.05, y + 1.0),
                        arrowprops=dict(arrowstyle="->", color=BLUE_ACCENT, lw=2.2))

    # Tamper Defense Box
    draw_card(ax, 0.6, 1.4, 13.8, 2.4, bg=CARD_BG, border=RED_ACCENT, lw=1.5, radius=0.03, glow=RED_ACCENT)
    draw_icon(ax, 1.2, 3.25, icon_type='fire', size=0.25, color=RED_ACCENT, bg='#1E293B')
    ax.text(1.6, 3.25, "Galois/Counter Mode (GCM) Tamper Detection Mechanism", va='center', color=RED_ACCENT, fontsize=11, fontweight='bold')

    td_cards = [
        ("1. Ciphertext Modification", "Attacker flips 1 bit in storage:\nC'[i] = C[i] XOR 0x01", 'fire', 0.9, 1.6, 3.9),
        ("2. GMAC Tag Computation", "Recipient evaluates GHASH over\nfinite field GF(2^128)", 'chip', 5.1, 1.6, 4.1),
        ("3. Tamper Rejection", "Tag' != Tag: HALT Decryption\nRaise InvalidTag Exception", 'shield', 9.5, 1.6, 4.6),
    ]
    for title, desc, itype, x, y, w in td_cards:
        draw_card(ax, x, y, w, 1.35, bg=RED_BG, border=RED_ACCENT, lw=1.1, radius=0.02)
        draw_icon(ax, x + 0.3, y + 0.85, icon_type=itype, size=0.18, color=RED_ACCENT, bg='#1E293B')
        ax.text(x + 0.6, y + 0.95, title, ha='left', va='center', color=TEXT_TITLE, fontsize=8.8, fontweight='bold')
        ax.text(x + 0.15, y + 0.45, desc, ha='left', va='center', color=TEXT_HIGHLIGHT, fontsize=8, linespacing=1.2)

    # Formula Box
    draw_card(ax, 0.6, 0.35, 13.8, 0.75, bg=CARD_BG, border=BORDER_MUTED, lw=1.2, radius=0.02)
    ax.text(7.5, 0.72, "Cryptographic Formulation: C_i = P_i XOR AES_K(J_0 + i) ; Tag = GHASH_H(A || C) XOR AES_K(J_0) in GF(2^128)", 
            ha='center', va='center', color=BLUE_ACCENT, fontsize=9.2, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '03_module3_authenticated_encryption.png')
    plt.savefig(path, bbox_inches='tight', dpi=230)
    plt.close()
    print(f"Generated {path}")

# ==============================================================================
# DIAGRAM 4: MODULE 4 (Split-Key Ephemeral Self-Destruct)
# ==============================================================================
def draw_module4():
    fig, ax = plt.subplots(figsize=(15, 8.5), dpi=230)
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 8.5)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    draw_card(ax, 0.6, 7.35, 13.8, 0.8, bg=AMBER_BG, border=AMBER_ACCENT, lw=2, radius=0.04, glow=AMBER_ACCENT)
    draw_icon(ax, 1.2, 7.75, icon_type='key', size=0.28, color=AMBER_ACCENT, bg='#1E293B')
    ax.text(1.7, 7.82, "MODULE 4: 2-of-2 Ephemeral Key Sharding & Cryptographic Self-Destruction", 
            va='center', color=TEXT_TITLE, fontsize=13, fontweight='bold')
    ax.text(1.7, 7.55, "Information-Theoretic Key Splitting | URL Hash Isolation | In-Memory RAM Stream | Memory Zeroization", 
            va='center', color=AMBER_ACCENT, fontsize=8.8)
    draw_pill(ax, 12.8, 7.58, "UNIT 2 & 4: SHARDING", bg=AMBER_BG, border=AMBER_ACCENT, text_color=AMBER_ACCENT)

    # Sharding
    draw_card(ax, 0.6, 4.3, 3.4, 2.5, bg=CARD_BG, border=AMBER_ACCENT, lw=1.5, radius=0.03, glow=AMBER_ACCENT)
    draw_icon(ax, 1.1, 6.3, icon_type='chip', size=0.24, color=AMBER_ACCENT, bg='#1E293B')
    ax.text(1.5, 6.3, "1. 256-bit DEK Generation", va='center', color=TEXT_TITLE, fontsize=9.8, fontweight='bold')
    ax.text(0.8, 5.1, "• DEK from Module 3\n• Split via 2-of-2 XOR:\n  Shard A = os.urandom(32)\n  Shard B = DEK XOR Shard A", 
            ha='left', va='center', color=TEXT_HIGHLIGHT, fontsize=8.5, linespacing=1.3)

    # Shard A
    draw_card(ax, 4.6, 5.4, 4.5, 1.4, bg=CYAN_BG, border=CYAN_ACCENT, lw=1.3, radius=0.02)
    draw_icon(ax, 5.0, 6.1, icon_type='key', size=0.20, color=CYAN_ACCENT, bg='#1E293B')
    ax.text(5.35, 6.2, "Shard A (Client URL Fragment)", va='center', color=CYAN_ACCENT, fontsize=9.2, fontweight='bold')
    ax.text(4.8, 5.75, "Placed in URL anchor: `/view/<id>#key=ShardA`\nServer never logs URL anchor in HTTP history", ha='left', va='center', color=TEXT_HIGHLIGHT, fontsize=7.8)

    # Shard B
    draw_card(ax, 4.6, 3.8, 4.5, 1.4, bg=RED_BG, border=RED_ACCENT, lw=1.3, radius=0.02)
    draw_icon(ax, 5.0, 4.5, icon_type='clock', size=0.20, color=RED_ACCENT, bg='#1E293B')
    ax.text(5.35, 4.6, "Shard B (Server Repository)", va='center', color=RED_ACCENT, fontsize=9.2, fontweight='bold')
    ax.text(4.8, 4.15, "Stored in SQLite with strict TTL countdown\nArmed for automated memory zeroization", ha='left', va='center', color=TEXT_HIGHLIGHT, fontsize=7.8)

    # Recombination & Self Destruct
    draw_card(ax, 9.7, 3.8, 4.7, 3.0, bg=CARD_BG, border=GREEN_ACCENT, lw=1.5, radius=0.03, glow=GREEN_ACCENT)
    draw_icon(ax, 10.2, 6.3, icon_type='check', size=0.22, color=GREEN_ACCENT, bg='#1E293B')
    ax.text(10.55, 6.3, "2. Recipient RAM Recombination", va='center', color=GREEN_ACCENT, fontsize=9.5, fontweight='bold')
    ax.text(10.0, 5.5, "DEK = Shard_A XOR Shard_B\nDecrypted strictly in volatile RAM\nStreamed to HTML5 canvas", ha='left', va='center', color=TEXT_HIGHLIGHT, fontsize=8.2, linespacing=1.2)
    draw_icon(ax, 10.2, 4.5, icon_type='fire', size=0.22, color=RED_ACCENT, bg='#1E293B')
    ax.text(10.55, 4.5, "3. Zeroization Self-Destruct", va='center', color=RED_ACCENT, fontsize=9.5, fontweight='bold')
    ax.text(10.0, 4.0, "TTL expires / Burn-on-Read triggers:\nShard B overwritten with 0x00", ha='left', va='center', color=TEXT_HIGHLIGHT, fontsize=8.0)

    # Connectors
    ax.annotate('', xy=(4.5, 6.1), xytext=(4.0, 5.6), arrowprops=dict(arrowstyle="->", color=AMBER_ACCENT, lw=2.2))
    ax.annotate('', xy=(4.5, 4.5), xytext=(4.0, 5.0), arrowprops=dict(arrowstyle="->", color=AMBER_ACCENT, lw=2.2))
    ax.annotate('', xy=(9.6, 5.8), xytext=(9.1, 6.1), arrowprops=dict(arrowstyle="->", color=CYAN_ACCENT, lw=2.2))
    ax.annotate('', xy=(9.6, 4.6), xytext=(9.1, 4.5), arrowprops=dict(arrowstyle="->", color=RED_ACCENT, lw=2.2))

    # Shannon Entropy Box
    draw_card(ax, 0.6, 1.4, 13.8, 2.0, bg=CARD_BG, border=BORDER_MUTED, lw=1.5, radius=0.03)
    draw_icon(ax, 1.2, 2.8, icon_type='lock', size=0.24, color=AMBER_ACCENT, bg='#1E293B')
    ax.text(1.6, 2.8, "Claude Shannon's Information-Theoretic Perfect Secrecy Guarantee", va='center', color=TEXT_TITLE, fontsize=10.5, fontweight='bold')
    ax.text(0.9, 1.95, "When Shard B is zeroized, the uncertainty of DEK given Shard A is identical to uniform distribution over 2^256 keys.\nPossession of Shard A + Ciphertext leaves exactly 256 bits of entropy. Brute force requires 1.15 x 10^77 computations (Mathematically Impossible).", 
            ha='left', va='center', color=TEXT_BODY, fontsize=8.5, linespacing=1.3)

    # Formula Box
    draw_card(ax, 0.6, 0.35, 13.8, 0.75, bg=CARD_BG, border=BORDER_MUTED, lw=1.2, radius=0.02)
    ax.text(7.5, 0.72, "Mathematical Formulation: S_1 = R in {0,1}^256 ; S_2 = DEK XOR S_1 ; H(DEK | S_1) = H(DEK) = 256 bits", 
            ha='center', va='center', color=AMBER_ACCENT, fontsize=9.2, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '04_module4_ephemeral_split_key.png')
    plt.savefig(path, bbox_inches='tight', dpi=230)
    plt.close()
    print(f"Generated {path}")

# ==============================================================================
# DIAGRAM 5: MODULE 5 (Hash Chain Audit Ledger)
# ==============================================================================
def draw_module5():
    fig, ax = plt.subplots(figsize=(15, 8.5), dpi=230)
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 8.5)
    ax.axis('off')
    fig.patch.set_facecolor(BG_CANVAS)

    draw_card(ax, 0.6, 7.35, 13.8, 0.8, bg=PURPLE_BG, border=PURPLE_ACCENT, lw=2, radius=0.04, glow=PURPLE_ACCENT)
    draw_icon(ax, 1.2, 7.75, icon_type='chain', size=0.28, color=PURPLE_ACCENT, bg='#1E293B')
    ax.text(1.7, 7.82, "MODULE 5: Tamper-Evident SHA-256 Hash-Chain Audit Ledger & Dashboard", 
            va='center', color=TEXT_TITLE, fontsize=13, fontweight='bold')
    ax.text(1.7, 7.55, "Chained Merkle-Damgard Blocks | Genesis Anchor | Traversal Verification | Intrusion Pinpointing", 
            va='center', color=PURPLE_ACCENT, fontsize=8.8)
    draw_pill(ax, 12.8, 7.58, "UNIT 3: HASH CHAIN", bg=PURPLE_BG, border=PURPLE_ACCENT, text_color=PURPLE_ACCENT)

    # 4 Chained Blocks
    chain_blocks = [
        ("Genesis Block #0", "Prev: 0000...0000\nEvent: LEDGER_INIT\nHash: e7c22ffe18...", 'database', 0.6, 4.4, 3.1),
        ("Audit Block #1", "Prev: e7c22ffe18...\nEvent: METADATA_EXTRACT\nHash: 84a9f3b17c...", 'radar', 4.0, 4.4, 3.2),
        ("Audit Block #2", "Prev: 84a9f3b17c...\nEvent: AES_ENCRYPTED\nHash: 51bc29fa41...", 'lock', 7.5, 4.4, 3.2),
        ("Audit Block #3", "Prev: 51bc29fa41...\nEvent: KEY_SHREDDED\nHash: 9f03b211dc...", 'fire', 11.0, 4.4, 3.4),
    ]
    for title, desc, itype, x, y, w in chain_blocks:
        draw_card(ax, x, y, w, 2.2, bg=PURPLE_BG, border=PURPLE_ACCENT, lw=1.4, radius=0.03, glow=PURPLE_ACCENT)
        draw_icon(ax, x + 0.4, y + 1.7, icon_type=itype, size=0.24, color=PURPLE_ACCENT, bg='#1E293B')
        ax.text(x + 0.8, y + 1.7, title, ha='left', va='center', color=TEXT_TITLE, fontsize=9.5, fontweight='bold')
        ax.text(x + 0.2, y + 0.85, desc, ha='left', va='center', color=TEXT_HIGHLIGHT, fontsize=8.2, linespacing=1.28, fontfamily='monospace')
        if x < 10.0:
            ax.annotate('', xy=(x + w + 0.3, y + 1.1), xytext=(x + w + 0.05, y + 1.1),
                        arrowprops=dict(arrowstyle="->", color=PURPLE_ACCENT, lw=2.4))

    # Verification Traversal Section
    draw_card(ax, 0.6, 1.4, 13.8, 2.4, bg=CARD_BG, border=GREEN_ACCENT, lw=1.5, radius=0.03, glow=GREEN_ACCENT)
    draw_icon(ax, 1.2, 3.25, icon_type='check', size=0.25, color=GREEN_ACCENT, bg='#1E293B')
    ax.text(1.6, 3.25, "Full Mathematical Ledger Integrity Verification Algorithm", va='center', color=GREEN_ACCENT, fontsize=11, fontweight='bold')

    v_cards = [
        ("Step 1: Pointer Check", "Verify b[i].prev_hash == b[i-1].block_hash\nEnsures strict chronological pointer continuity", 'chain', 0.9, 1.6, 3.9),
        ("Step 2: Hash Recomputation", "Recompute SHA-256(i || prev || event || data || T)\nVerify recomputed digest == stored block_hash", 'chip', 5.1, 1.6, 4.1),
        ("Step 3: Tamper Pinpoint", "If any mismatch occurs, traversal flags:\nINTEGRITY_VIOLATION at Block #k immediately", 'fire', 9.5, 1.6, 4.6),
    ]
    for title, desc, itype, x, y, w in v_cards:
        draw_card(ax, x, y, w, 1.35, bg=GREEN_BG, border=GREEN_ACCENT, lw=1.1, radius=0.02)
        draw_icon(ax, x + 0.3, y + 0.85, icon_type=itype, size=0.18, color=GREEN_ACCENT, bg='#1E293B')
        ax.text(x + 0.6, y + 0.95, title, ha='left', va='center', color=TEXT_TITLE, fontsize=8.8, fontweight='bold')
        ax.text(x + 0.15, y + 0.45, desc, ha='left', va='center', color=TEXT_HIGHLIGHT, fontsize=8, linespacing=1.2)

    # Formula Box
    draw_card(ax, 0.6, 0.35, 13.8, 0.75, bg=CARD_BG, border=BORDER_MUTED, lw=1.2, radius=0.02)
    ax.text(7.5, 0.72, "Cryptographic Formulation: H_i = SHA-256( i || H_{i-1} || Event_Type || Event_Data || Timestamp ) ; H_0 = SHA-256(Genesis)", 
            ha='center', va='center', color=PURPLE_ACCENT, fontsize=9.2, fontweight='bold', fontfamily='monospace')

    plt.tight_layout()
    path = os.path.join('diagrams', '05_module5_hash_chain_audit.png')
    plt.savefig(path, bbox_inches='tight', dpi=230)
    plt.close()
    print(f"Generated {path}")

if __name__ == '__main__':
    draw_master_architecture()
    draw_module1()
    draw_module2()
    draw_module3()
    draw_module4()
    draw_module5()
    print("ALL 6 ATTRACTIVE HIGH-RESOLUTION DIAGRAMS GENERATED SUCCESSFULLY!")
