"""Generate all 15 Gemini-chan cursors (12 multi-res .cur + 3 multi-res .ani)
using 256x256 supersampled SVGs rendered via Headless Chrome with exact
White+Black difference matting for flawless anti-aliased transparency.
"""

import argparse
import base64
import math
import os
import shutil
import subprocess
import sys
import tempfile
from typing import Callable, Dict, List, Tuple

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cursor_io import encode_cur_bytes, write_ani, write_cur

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(ROOT, "build", "assets")
PREVIEW_DIR = os.path.join(ROOT, "build", "frames_preview")
WEB_CURSORS_DIR = os.path.join(ROOT, "docs", "web_cursors")
os.makedirs(PREVIEW_DIR, exist_ok=True)
os.makedirs(WEB_CURSORS_DIR, exist_ok=True)

def _find_browser() -> str:
    env_p = os.environ.get("CHROME_PATH")
    if env_p and os.path.isfile(env_p):
        return env_p
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for p in candidates:
        if os.path.isfile(p):
            return p
    raise FileNotFoundError(
        "No Chromium browser (Chrome/Edge) found for SVG rendering. "
        "Install Chrome/Edge or set the CHROME_PATH environment variable."
    )


CHROME_PATH = _find_browser()
CELL = 256  # 4x supersampled relative to 64x64
SIZES_CUR = [32, 48, 64, 96, 128]
SIZES_ANI = [32, 48, 64, 96]
VISUAL_SCALE = 0.78

PRESETS = {
    "standard": ("navy", 0.78, "cursors"),
    "mini": ("navy", 0.68, "cursors_mini"),
    "large": ("navy", 0.95, "cursors_large"),
    "pink": ("pink", 0.78, "cursors_pink"),
    "pink_mini": ("pink", 0.68, "cursors_pink_mini"),
    "pink_large": ("pink", 0.95, "cursors_pink_large"),
}


def scale_about(inner: str, hx64: int, hy64: int, scale: float = VISUAL_SCALE) -> str:
    hx, hy = hx64 * 4.0, hy64 * 4.0
    return f'<g transform="translate({hx:.2f},{hy:.2f}) scale({scale:.4f}) translate({-hx:.2f},{-hy:.2f})">{inner}</g>'


def img_data_uri(filename: str) -> str:
    p = os.path.join(ASSETS_DIR, filename)
    with open(p, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:image/png;base64,{b64}"


ASSETS = {
    "wink": img_data_uri("chibi_wink.png"),
    "happy": img_data_uri("chibi_happy.png"),
    "no": img_data_uri("chibi_no.png"),
    "curious": img_data_uri("chibi_curious.png"),
    "tail": img_data_uri("cat_tail.png"),
    "tail_pink": img_data_uri("cat_tail_pink.png"),
    "busy_happy_idle": img_data_uri("busy_happy_idle.png"),
    "busy_happy_ear_out": img_data_uri("busy_happy_ear_out.png"),
    "busy_happy_ear_L": img_data_uri("busy_happy_ear_L.png"),
    "busy_wink_idle": img_data_uri("busy_wink_idle.png"),
    "busy_wink_ear_out": img_data_uri("busy_wink_ear_out.png"),
}

# Shared SVG <defs> palette matching the reference sheet
SHARED_DEFS = """
  <defs>
    <!-- Deep Indigo Navy body gradient -->
    <linearGradient id="navyBody" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#4A4596"/>
      <stop offset="45%" stop-color="#282558"/>
      <stop offset="100%" stop-color="#171436"/>
    </linearGradient>
    <linearGradient id="navyLight" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#6963BD"/>
      <stop offset="100%" stop-color="#2D2963"/>
    </linearGradient>
    <linearGradient id="navyDark" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2A265C"/>
      <stop offset="100%" stop-color="#13102E"/>
    </linearGradient>

    <!-- Warm Champagne Gold gradient -->
    <linearGradient id="gold" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFF5CC"/>
      <stop offset="35%" stop-color="#F0CA7B"/>
      <stop offset="72%" stop-color="#C99646"/>
      <stop offset="100%" stop-color="#8C5E26"/>
    </linearGradient>
    <linearGradient id="goldVert" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFF6D1"/>
      <stop offset="50%" stop-color="#E5B969"/>
      <stop offset="100%" stop-color="#9A6B2F"/>
    </linearGradient>

    <!-- Iridescent Gemini Star gradients -->
    <linearGradient id="starTL" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#9CEEFF"/>
      <stop offset="100%" stop-color="#7BA7FF"/>
    </linearGradient>
    <linearGradient id="starTR" x1="100%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F9B8FF"/>
      <stop offset="100%" stop-color="#B08FFF"/>
    </linearGradient>
    <linearGradient id="starBL" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#7FD0FF"/>
      <stop offset="100%" stop-color="#A18FFF"/>
    </linearGradient>
    <linearGradient id="starBR" x1="100%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#FFA3E6"/>
      <stop offset="100%" stop-color="#C58BFF"/>
    </linearGradient>
    <radialGradient id="starGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.95"/>
      <stop offset="42%" stop-color="#BFE8FF" stop-opacity="0.55"/>
      <stop offset="78%" stop-color="#D89CFF" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#D89CFF" stop-opacity="0"/>
    </radialGradient>

    <!-- Orbital ring rainbow gradient -->
    <linearGradient id="irisRing" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7CE5FF"/>
      <stop offset="35%" stop-color="#96A1FF"/>
      <stop offset="70%" stop-color="#D694FF"/>
      <stop offset="100%" stop-color="#FFA3DF"/>
    </linearGradient>

    <!-- Cat ear fur gradient -->
    <linearGradient id="earFur" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#8B8BE8"/>
      <stop offset="60%" stop-color="#AB94F2"/>
      <stop offset="100%" stop-color="#D89BF2"/>
    </linearGradient>
    <linearGradient id="earPink" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFC2DA"/>
      <stop offset="100%" stop-color="#FFEAF2"/>
    </linearGradient>

    <!-- Prohibition crimson gradient -->
    <linearGradient id="crimson" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FF6B98"/>
      <stop offset="50%" stop-color="#E62F66"/>
      <stop offset="100%" stop-color="#9E1642"/>
    </linearGradient>

    <!-- Anime white glove gradient -->
    <linearGradient id="gloveGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="65%" stop-color="#F1ECFF"/>
      <stop offset="100%" stop-color="#D3C8F2"/>
    </linearGradient>

    <!-- Crisp subtle shadow for depth -->
    <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="drop" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#141030" flood-opacity="0.38"/>
    </filter>

    <clipPath id="circleClipHelp">
      <circle cx="176" cy="176" r="56"/>
    </clipPath>
    <clipPath id="circleClipNo">
      <circle cx="128" cy="134" r="78"/>
    </clipPath>
    <clipPath id="circleClipPerson">
      <circle cx="184" cy="182" r="46"/>
    </clipPath>
  </defs>
"""


def gemini_star_svg(cx: float, cy: float, r: float, rot: float = 0.0, stroke_w: float = 4.0, glow: bool = True, inner_ratio: float = 0.28) -> str:
    """Faceted 4-pointed iridescent Gemini star with gold bezel and white core."""
    k = inner_ratio * r
    parts = [f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({rot:.2f})">']
    if glow:
        parts.append(f'<circle cx="0" cy="0" r="{r*1.12:.2f}" fill="url(#starGlow)"/>')
    # Outer white rim for crisp contrast if large
    d_outer = (
        f"M 0,{-r:.2f} Q {k*0.65:.2f},{-k*0.65:.2f} {r:.2f},0 "
        f"Q {k*0.65:.2f},{k*0.65:.2f} 0,{r:.2f} "
        f"Q {-k*0.65:.2f},{k*0.65:.2f} {-r:.2f},0 "
        f"Q {-k*0.65:.2f},{-k*0.65:.2f} 0,{-r:.2f} Z"
    )
    parts.append(f'<path d="{d_outer}" fill="url(#gold)" stroke="#1A173B" stroke-width="{stroke_w:.2f}" stroke-linejoin="round"/>')

    # Inner 4 facets (inset slightly so gold bezel shows)
    ir = r * 0.80
    ik = k * 0.82
    pN = (0, -ir)
    pE = (ir, 0)
    pS = (0, ir)
    pW = (-ir, 0)
    cNE = (ik * 0.65, -ik * 0.65)
    cSE = (ik * 0.65, ik * 0.65)
    cSW = (-ik * 0.65, ik * 0.65)
    cNW = (-ik * 0.65, -ik * 0.65)

    # 8 half-facet triangles around origin for authentic crystalline look
    facets = [
        (pN, cNW, "#D2F7FF"),
        (pN, cNE, "#FFFFFF"),
        (pE, cNE, "#FFD4F5"),
        (pE, cSE, "#E099FF"),
        (pS, cSE, "#C68CFF"),
        (pS, cSW, "#90B4FF"),
        (pW, cSW, "#82D2FF"),
        (pW, cNW, "#9CEAFF"),
    ]
    for (x1, y1), (x2, y2), col in facets:
        parts.append(f'<polygon points="0,0 {x1:.2f},{y1:.2f} {x2:.2f},{y2:.2f}" fill="{col}"/>')

    # Bright diamond glint center
    cr = r * 0.24
    parts.append(f'<path d="M 0,{-cr:.2f} Q 0,0 {cr:.2f},0 Q 0,0 0,{cr:.2f} Q 0,0 {-cr:.2f},0 Q 0,0 0,{-cr:.2f} Z" fill="#FFFFFF"/>')
    parts.append("</g>")
    return "".join(parts)


def mini_sparkle_svg(cx: float, cy: float, r: float, fill: str = "#FFF5CC", stroke: str = "#1A173B", sw: float = 2.5) -> str:
    d = f"M {cx:.2f},{cy-r:.2f} Q {cx:.2f},{cy:.2f} {cx+r:.2f},{cy:.2f} Q {cx:.2f},{cy:.2f} {cx:.2f},{cy+r:.2f} Q {cx:.2f},{cy:.2f} {cx-r:.2f},{cy:.2f} Q {cx:.2f},{cy:.2f} {cx:.2f},{cy-r:.2f} Z"
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'


def cat_ear_pair_svg(x: float, y: float, scale: float = 1.0, rot: float = 0.0) -> str:
    """Pair of cute Gemini-chan cat ears (periwinkle outer + pink inner fluff)."""
    return f'''
    <g transform="translate({x:.2f},{y:.2f}) rotate({rot:.2f}) scale({scale:.3f})">
      <!-- Left Ear -->
      <path d="M -30,10 Q -36,-22 -24,-34 Q -6,-18 2,-4 Z" fill="url(#earFur)" stroke="#FFFFFF" stroke-width="6.5" stroke-linejoin="round"/>
      <path d="M -30,10 Q -36,-22 -24,-34 Q -6,-18 2,-4 Z" fill="url(#earFur)" stroke="#1A173B" stroke-width="3.6" stroke-linejoin="round"/>
      <path d="M -25,4 Q -28,-14 -21,-23 Q -11,-14 -5,-4 Z" fill="url(#earPink)"/>
      <!-- Right Ear -->
      <path d="M 30,10 Q 36,-22 24,-34 Q 6,-18 -2,-4 Z" fill="url(#earFur)" stroke="#FFFFFF" stroke-width="6.5" stroke-linejoin="round"/>
      <path d="M 30,10 Q 36,-22 24,-34 Q 6,-18 -2,-4 Z" fill="url(#earFur)" stroke="#1A173B" stroke-width="3.6" stroke-linejoin="round"/>
      <path d="M 25,4 Q 28,-14 21,-23 Q 11,-14 5,-4 Z" fill="url(#earPink)"/>
    </g>'''


def normal_arrow_body(scale: float = 1.0, tx: float = 0.0, ty: float = 0.0, with_dangles: bool = True) -> str:
    """Ornate Gemini-chan pointer with exact tip at (16, 16) when tx=ty=0, scale=1."""
    # Tip is ALWAYS anchored at (16,16) in local coordinates
    d_outer = "M 16,16 L 16,168 L 58,128 L 94,186 L 122,170 L 87,113 L 146,110 Z"
    d_inner_left = "M 22,29 L 22,152 L 58,118 Z"
    d_inner_right = "M 22,29 L 58,118 L 130,105 Z"

    # Single cute tilted cat ear on shoulder + second peeking behind
    ears = '''
      <g transform="translate(88,58) rotate(36)">
        <!-- Back-right ear -->
        <path d="M 10,8 Q 22,-22 40,-34 Q 44,-6 38,14 Z" fill="url(#earFur)" stroke="#FFFFFF" stroke-width="10" stroke-linejoin="round"/>
        <path d="M 10,8 Q 22,-22 40,-34 Q 44,-6 38,14 Z" fill="url(#earFur)" stroke="#1A173B" stroke-width="5" stroke-linejoin="round"/>
        <path d="M 18,6 Q 26,-13 36,-22 Q 38,-4 33,10 Z" fill="url(#earPink)"/>
      </g>
      <g transform="translate(36,10) rotate(-6)">
        <path d="M 0,14 Q -8,-14 6,-28 Q 24,-10 30,12 Z" fill="url(#earFur)" stroke="#FFFFFF" stroke-width="10" stroke-linejoin="round"/>
        <path d="M 0,14 Q -8,-14 6,-28 Q 24,-10 30,12 Z" fill="url(#earFur)" stroke="#1A173B" stroke-width="5" stroke-linejoin="round"/>
        <path d="M 5,10 Q 1,-9 8,-18 Q 18,-6 22,9 Z" fill="url(#earPink)"/>
      </g>
    '''
    # Use a cleaner symmetrical pair of tiny cat ears riding the top-right diagonal edge!
    ears = '''
      <g transform="translate(90,62) rotate(40)">
        <path d="M -32,12 Q -36,-18 -20,-34 Q -2,-14 4,8 Z" fill="url(#earFur)" stroke="#FFFFFF" stroke-width="9" stroke-linejoin="round"/>
        <path d="M -32,12 Q -36,-18 -20,-34 Q -2,-14 4,8 Z" fill="url(#earFur)" stroke="#1A173B" stroke-width="4.5" stroke-linejoin="round"/>
        <path d="M -25,8 Q -28,-10 -19,-22 Q -8,-10 -4,6 Z" fill="url(#earPink)"/>
        <path d="M 32,12 Q 36,-18 20,-34 Q 2,-14 -4,8 Z" fill="url(#earFur)" stroke="#FFFFFF" stroke-width="9" stroke-linejoin="round"/>
        <path d="M 32,12 Q 36,-18 20,-34 Q 2,-14 -4,8 Z" fill="url(#earFur)" stroke="#1A173B" stroke-width="4.5" stroke-linejoin="round"/>
        <path d="M 25,8 Q 28,-10 19,-22 Q 8,-10 4,6 Z" fill="url(#earPink)"/>
      </g>
    '''

    dangles = ""
    if with_dangles:
        dangles = f'''
        <!-- Deep indigo ribbon tail + dangling gold star chain -->
        <path d="M 102,166 Q 126,184 148,176 Q 134,196 112,190 Z" fill="url(#navyBody)" stroke="#FFFFFF" stroke-width="7" stroke-linejoin="round"/>
        <path d="M 102,166 Q 126,184 148,176 Q 134,196 112,190 Z" fill="url(#navyBody)" stroke="#1A173B" stroke-width="3.6" stroke-linejoin="round"/>
        <path d="M 108,170 Q 124,182 138,178" fill="none" stroke="url(#gold)" stroke-width="3" stroke-linecap="round"/>
        <!-- Dangling mini gold charm chain -->
        <line x1="112" y1="176" x2="118" y2="210" stroke="#FFFFFF" stroke-width="11" stroke-linecap="round"/>
        <line x1="112" y1="176" x2="118" y2="210" stroke="#1A173B" stroke-width="7" stroke-linecap="round"/>
        <line x1="112" y1="176" x2="118" y2="210" stroke="url(#gold)" stroke-width="3.5" stroke-linecap="round"/>
        {mini_sparkle_svg(119, 214, 15, fill="#FFE699", stroke="#1A173B", sw=3.2)}
        {mini_sparkle_svg(152, 198, 12, fill="#D5F4FF", stroke="#1A173B", sw=3.0)}
        '''

    # Transform around (16,16) so tip stays pinned precisely at (16,16)
    return f'''
    <g transform="translate({tx + 16:.2f},{ty + 16:.2f}) scale({scale:.4f}) translate(-16,-16)">
      {dangles}
      {ears}
      <!-- Pearlescent white outer halo -->
      <path d="{d_outer}" fill="none" stroke="#FFFFFF" stroke-width="22" stroke-linejoin="round" stroke-linecap="round"/>
      <!-- Dark indigo crisp outline -->
      <path d="{d_outer}" fill="url(#navyBody)" stroke="#1A173B" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>
      <!-- Beveled faceted wings -->
      <path d="{d_inner_left}" fill="#4F4B9E"/>
      <path d="{d_inner_right}" fill="#231F52"/>
      <!-- Champagne gold inner bevel frame -->
      <path d="M 20,25 L 20,156 L 58,120 L 94,179 L 114,167 L 80,108 L 136,105 Z" fill="none" stroke="url(#gold)" stroke-width="6.5" stroke-linejoin="round"/>
      <!-- Sharp tip diamond highlight -->
      <path d="M 16,16 L 34,42 L 22,52 Z" fill="#FFFFFF" opacity="0.88"/>
      <!-- Center Gemini 4-pointed star gem -->
      {gemini_star_svg(56, 89, 27, rot=0, stroke_w=3.2, glow=True)}
      <!-- Tiny sparkle beside tail -->
      {mini_sparkle_svg(102, 148, 8.5, fill="#FFF8D6", stroke="#1A173B", sw=1.8)}
    </g>'''


# ==============================================================================
# Individual Cursor Builders (all return inner SVG content for 256x256 viewBox)
# ==============================================================================

def svg_01_normal() -> str:
    return f'<g filter="url(#drop)">{normal_arrow_body(scale=1.10, tx=0, ty=0, with_dangles=True)}</g>'


def svg_01_normal_breathe(frame: int, total: int = 8) -> str:
    """Calm breathing-star normal pointer: rock-steady arrow tip & silhouette,
    frame 0 is exact idle; frames 1..7 sweep a soft pearlescent shimmer across the star & charms.
    """
    base = normal_arrow_body(scale=1.10, tx=0, ty=0, with_dangles=True)
    if frame == 0:
        return f'<g filter="url(#drop)">{base}</g>'

    # Smooth bell pulse peaking around frame 4 (0 -> 1 -> 0 across frames 1..7)
    p = math.sin((frame / total) * math.pi)
    glow_r = 28.0 + 18.0 * p
    glow_op = 0.25 + 0.65 * p
    glint_r = 16.0 + 14.0 * p
    glint_rot = (frame - 4) * 10.0
    charm_op = 0.35 + 0.60 * p

    # Exact transformed coordinates of normal_arrow_body(scale=1.10, tx=0, ty=0):
    # star (56,89) -> (60.0, 96.3); gold charm (119,214) -> (129.3, 233.8); cyan charm (152,198) -> (165.6, 216.2)
    return f'''
    <g filter="url(#drop)">
      {base}
      <!-- Soft breathing aura over inlaid Gemini star -->
      <circle cx="60.0" cy="96.3" r="{glow_r:.2f}" fill="url(#starGlow)" opacity="{glow_op:.3f}"/>
      <g transform="translate(60.0,96.3) rotate({glint_rot:.2f})" opacity="{min(1.0, p * 1.15):.3f}">
        <path d="M 0,{-glint_r:.2f} Q 0,0 {glint_r:.2f},0 Q 0,0 0,{glint_r:.2f} Q 0,0 {-glint_r:.2f},0 Q 0,0 0,{-glint_r:.2f} Z" fill="#FFFFFF"/>
      </g>
      <!-- Gentle twinkle on dangling charms -->
      <circle cx="129.3" cy="233.8" r="{8 + 9 * p:.2f}" fill="url(#starGlow)" opacity="{charm_op:.3f}"/>
      <circle cx="165.6" cy="216.2" r="{7 + 8 * p:.2f}" fill="url(#starGlow)" opacity="{charm_op:.3f}"/>
    </g>'''


def svg_02_help() -> str:
    # Compact normal arrow at top-left + bold high-contrast champagne-gold ? with mini cat ears & Gemini star dot
    q_path = "M 145,126 C 145,98 219,98 219,128 C 219,154 182,154 182,184"
    return f'''
    <g filter="url(#drop)">
      {normal_arrow_body(scale=0.80, tx=0, ty=0, with_dangles=False)}
      <!-- Playful mini blue-purple cat ears perched atop the ? arch -->
      <g transform="translate(182,98)">
        <path d="M -30,10 Q -36,-16 -20,-28 Q -6,-12 -2,6 Z" fill="url(#earFur)" stroke="#FFFFFF" stroke-width="9" stroke-linejoin="round"/>
        <path d="M -30,10 Q -36,-16 -20,-28 Q -6,-12 -2,6 Z" fill="url(#earFur)" stroke="#1A173B" stroke-width="4.5" stroke-linejoin="round"/>
        <path d="M -24,6 Q -27,-9 -19,-18 Q -11,-9 -8,5 Z" fill="url(#earPink)"/>
        <path d="M 30,10 Q 36,-16 20,-28 Q 6,-12 2,6 Z" fill="url(#earFur)" stroke="#FFFFFF" stroke-width="9" stroke-linejoin="round"/>
        <path d="M 30,10 Q 36,-16 20,-28 Q 6,-12 2,6 Z" fill="url(#earFur)" stroke="#1A173B" stroke-width="4.5" stroke-linejoin="round"/>
        <path d="M 24,6 Q 27,-9 19,-18 Q 11,-9 8,5 Z" fill="url(#earPink)"/>
      </g>
      <!-- Ultra-legible champagne-gold question mark arch -->
      <path d="{q_path}" fill="none" stroke="#FFFFFF" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="{q_path}" fill="none" stroke="#1A173B" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="{q_path}" fill="none" stroke="url(#gold)" stroke-width="23" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Subtle bright iridescent highlight along upper curve -->
      <path d="M 152,118 C 160,105 202,104 210,120" fill="none" stroke="#FFF9DE" stroke-width="6" stroke-linecap="round" opacity="0.88"/>
      <!-- Tiny accent sparkle near upper-right arch -->
      {mini_sparkle_svg(230, 108, 10, fill="#BFE8FF", stroke="#1A173B", sw=2.2)}
      <!-- Bottom dot as gleaming iridescent 4-pointed Gemini star -->
      {gemini_star_svg(182, 222, 24, rot=0, stroke_w=3.2, glow=True)}
    </g>'''


def svg_03_working(frame: int, total: int = 12) -> str:
    t = frame / total
    ang = t * 90.0  # 4-point star repeats seamlessly every 90 deg
    orbit = t * 360.0
    wag = math.sin(t * 2 * math.pi) * 20.0
    rad1 = math.radians(orbit)
    rad2 = math.radians(orbit + 180.0)
    ox1, oy1 = 170 + 44 * math.cos(rad1), 178 + 44 * math.sin(rad1)
    ox2, oy2 = 170 + 44 * math.cos(rad2), 178 + 44 * math.sin(rad2)
    twinkle1 = 13 + 4 * math.sin(t * 2 * math.pi)
    twinkle2 = 13 + 4 * math.sin(t * 2 * math.pi + math.pi)

    return f'''
    <g filter="url(#drop)">
      {normal_arrow_body(scale=0.80, tx=0, ty=0, with_dangles=False)}
      <!-- Peeking wagging fluffy cat tail behind spinner (prominent right arc) -->
      <g transform="translate(174,174) rotate({wag - 34:.2f})">
        <image href="{ASSETS['tail']}" x="-8" y="-76" width="106" height="106" preserveAspectRatio="xMidYMid meet"/>
      </g>
      <!-- Rotating iridescent ring -->
      <circle cx="170" cy="178" r="46" fill="none" stroke="#FFFFFF" stroke-width="14" opacity="0.92"/>
      <circle cx="170" cy="178" r="46" fill="rgba(34,29,74,0.72)" stroke="#1A173B" stroke-width="9"/>
      <circle cx="170" cy="178" r="46" fill="none" stroke="url(#irisRing)" stroke-width="5.5" stroke-dasharray="48 16" transform="rotate({orbit:.2f},170,178)"/>
      <circle cx="170" cy="178" r="35" fill="none" stroke="url(#gold)" stroke-width="2.5" stroke-dasharray="8 8" transform="rotate({-orbit*0.5:.2f},170,178)"/>
      <!-- Center rotating Gemini star -->
      {gemini_star_svg(170, 178, 38, rot=ang, stroke_w=3.5, glow=True)}
      <!-- Two orbiting mini stars -->
      {mini_sparkle_svg(ox1, oy1, twinkle1, fill="#FFF6C4", stroke="#1A173B", sw=2.6)}
      {mini_sparkle_svg(ox2, oy2, twinkle2, fill="#B8F0FF", stroke="#1A173B", sw=2.6)}
    </g>'''


def svg_04_busy(frame: int, total: int = 16) -> str:
    t = frame / total
    bob = math.sin(t * 2 * math.pi) * 8.0
    wag = math.sin(t * 2 * math.pi) * 19.0
    orbit = t * 360.0
    ring_rot = t * 360.0

    # Natural wink + cat-ear twitch + playful micro-tilt/squash schedule (16 frames @ 15fps)
    # (asset_key, tilt_deg, sx, sy, extra_dy)
    pose_seq = [
        ("busy_happy_idle", 0.0, 1.00, 1.00, 0.0),      # F0
        ("busy_happy_idle", -1.0, 1.00, 1.00, 0.0),     # F1
        ("busy_happy_ear_L", -2.0, 1.01, 0.99, 1.0),    # F2  left ear flick
        ("busy_happy_ear_L", -1.5, 1.01, 0.99, 0.5),    # F3
        ("busy_happy_idle", 0.0, 1.00, 1.00, 0.0),      # F4
        ("busy_happy_idle", 0.5, 1.00, 1.00, 0.0),      # F5
        ("busy_happy_ear_out", 0.0, 1.02, 0.98, 2.0),   # F6  ear dip anticipation
        ("busy_happy_idle", 0.0, 0.99, 1.01, -1.0),     # F7
        ("busy_happy_idle", 1.0, 1.00, 1.00, 0.0),      # F8
        ("busy_wink_ear_out", 3.0, 1.03, 0.97, 2.5),    # F9  enter playful wink + ear dip
        ("busy_wink_idle", 3.0, 1.01, 0.99, 1.0),       # F10 hold wink
        ("busy_wink_idle", 2.5, 1.00, 1.00, 0.0),       # F11 hold wink
        ("busy_wink_idle", 2.0, 1.00, 1.00, 0.0),       # F12 hold wink
        ("busy_wink_ear_out", 1.5, 1.02, 0.98, 1.5),    # F13 ear wiggle out of wink
        ("busy_happy_ear_out", -1.0, 0.98, 1.03, -2.0), # F14 pop open bounce
        ("busy_happy_idle", -0.5, 1.00, 1.00, 0.0),     # F15 settle to loop start
    ]
    asset_key, tilt, sx, sy, edy = pose_seq[frame % len(pose_seq)]

    orbit_stars = []
    cols = ["#FFF3BD", "#9DEEFF", "#FFB8EE", "#C9A3FF"]
    for i in range(4):
        a = math.radians(orbit + i * 90.0)
        sx_p = 128 + 92 * math.cos(a)
        sy_p = 128 + 92 * math.sin(a)
        sr = 14 + 5 * math.sin(t * 2 * math.pi * 2 + i * 1.57)
        orbit_stars.append(mini_sparkle_svg(sx_p, sy_p, sr, fill=cols[i], stroke="#1A173B", sw=2.8))

    return f'''
    <g filter="url(#drop)">
      <!-- Fluffy cat tail wagging behind chibi -->
      <g transform="translate(154,154) rotate({wag - 28:.2f})">
        <image href="{ASSETS['tail']}" x="-14" y="-92" width="128" height="128" preserveAspectRatio="xMidYMid meet"/>
      </g>
      <!-- Outer energy orbital halo -->
      <circle cx="128" cy="128" r="92" fill="none" stroke="#FFFFFF" stroke-width="11" opacity="0.88"/>
      <circle cx="128" cy="128" r="92" fill="none" stroke="url(#irisRing)" stroke-width="6.5" stroke-dasharray="58 22" transform="rotate({ring_rot:.2f},128,128)"/>
      <circle cx="128" cy="128" r="82" fill="none" stroke="url(#gold)" stroke-width="3" stroke-dasharray="10 10" transform="rotate({-ring_rot:.2f},128,128)"/>
      <!-- Animated Chibi Gemini-chan: vivid heterochromia + wink + cat-ear twitch -->
      <g transform="translate(128,{128 + bob + edy:.2f}) rotate({tilt:.2f}) scale({sx:.3f},{sy:.3f}) translate(-128,-128)">
        <image href="{ASSETS[asset_key]}" x="42" y="38" width="172" height="172" preserveAspectRatio="xMidYMid meet"/>
      </g>
      <!-- 4 Orbiting Gemini mini-stars -->
      {''.join(orbit_stars)}
    </g>'''


def svg_05_precision() -> str:
    arms = []
    for angle in (0, 90, 180, 270):
        arms.append(f'''
        <g transform="translate(128,128) rotate({angle})">
          <!-- White contrast halo -->
          <polygon points="0,-108 11,-34 0,-22 -11,-34" fill="none" stroke="#FFFFFF" stroke-width="13" stroke-linejoin="round"/>
          <!-- Main dark indigo arm -->
          <polygon points="0,-108 11,-34 0,-22 -11,-34" fill="url(#navyBody)" stroke="#1A173B" stroke-width="5.5" stroke-linejoin="round"/>
          <!-- Champagne gold inner needle -->
          <polygon points="0,-96 4.5,-38 0,-28 -4.5,-38" fill="url(#gold)"/>
        </g>''')
    return f'''
    <g filter="url(#drop)">
      <!-- Subtle astronomical ring -->
      <circle cx="128" cy="128" r="64" fill="none" stroke="#FFFFFF" stroke-width="10" opacity="0.9"/>
      <circle cx="128" cy="128" r="64" fill="none" stroke="#1A173B" stroke-width="6.5" stroke-dasharray="22 14"/>
      <circle cx="128" cy="128" r="64" fill="none" stroke="url(#gold)" stroke-width="3.5" stroke-dasharray="22 14"/>
      {''.join(arms)}
      <!-- Tiny glowing center targeting star at exact (128,128) -->
      {mini_sparkle_svg(128, 128, 15, fill="#A8F0FF", stroke="#1A173B", sw=2.6)}
      <circle cx="128" cy="128" r="3.5" fill="#FFFFFF"/>
    </g>'''


def svg_06_text() -> str:
    # Sleek vertical navy & gold I-beam with cat-ear top serif and slender prism-star center
    # Narrow stem + elongated vertical diamond prism keeps code/punctuation 100% unobstructed
    d = (
        "M 88,28 L 107,18 L 128,42 L 149,18 L 168,28 "
        "L 155,51 L 137,54 L 137,202 L 166,210 L 166,230 "
        "L 90,230 L 90,210 L 119,202 L 119,54 L 101,51 Z"
    )
    prism = "M 128,104 Q 131,125 138,128 Q 131,131 128,152 Q 125,131 118,128 Q 125,125 128,104 Z"
    return f'''
    <g filter="url(#drop)">
      <path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="22" stroke-linejoin="round"/>
      <path d="{d}" fill="url(#navyBody)" stroke="#1A173B" stroke-width="7" stroke-linejoin="round"/>
      <!-- Pink inner ear accents on top serif -->
      <polygon points="100,32 109,26 118,41 105,45" fill="url(#earPink)"/>
      <polygon points="156,32 147,26 138,41 151,45" fill="url(#earPink)"/>
      <!-- Slimmer champagne-gold vertical core stem -->
      <rect x="124.5" y="48" width="7" height="162" rx="3.5" fill="url(#gold)"/>
      <!-- Gold bottom trim -->
      <rect x="97" y="216" width="62" height="7" rx="3.5" fill="url(#gold)"/>
      <!-- Slender elongated iridescent prism-star flush with stem -->
      <path d="{prism}" fill="url(#irisRing)" stroke="#1A173B" stroke-width="3.6" stroke-linejoin="round"/>
      <path d="{prism}" fill="none" stroke="url(#gold)" stroke-width="1.6" stroke-linejoin="round"/>
      <polygon points="128,110 133,128 128,146 123,128" fill="#FFFFFF" opacity="0.82"/>
    </g>'''


def svg_07_handwriting() -> str:
    # Diagonal magic stylus pen with nib precisely at (24, 232) [hotspot (6,58) on 64x64]
    # Vector from tip (24,232) toward top-right (200,56) -> angle -45 deg
    return f'''
    <g filter="url(#drop)">
      <g transform="translate(24,232) rotate(-45)">
        <!-- Fluttering deep-indigo ribbon behind finial -->
        <path d="M 206,-6 Q 238,-38 258,-22 Q 238,-2 222,12 Z" fill="url(#navyBody)" stroke="#FFFFFF" stroke-width="7" stroke-linejoin="round"/>
        <path d="M 206,-6 Q 238,-38 258,-22 Q 238,-2 222,12 Z" fill="url(#navyBody)" stroke="#1A173B" stroke-width="3.5" stroke-linejoin="round"/>
        <!-- White contrast halo around entire pen -->
        <path d="M 0,0 L 58,-22 L 204,-20 L 214,0 L 204,20 L 58,22 Z" fill="none" stroke="#FFFFFF" stroke-width="16" stroke-linejoin="round"/>
        <!-- Gold nib -->
        <path d="M 0,0 L 56,-21 L 56,21 Z" fill="url(#gold)" stroke="#1A173B" stroke-width="6.5" stroke-linejoin="round"/>
        <line x1="0" y1="0" x2="36" y2="0" stroke="#1A173B" stroke-width="4" stroke-linecap="round"/>
        <circle cx="38" cy="0" r="5" fill="#1A173B"/>
        <!-- Deep indigo faceted barrel -->
        <path d="M 56,-21 L 198,-19 L 210,0 L 198,19 L 56,21 Z" fill="url(#navyBody)" stroke="#1A173B" stroke-width="6.5" stroke-linejoin="round"/>
        <polygon points="58,-15 196,-14 196,-2 58,-2" fill="#524CA8"/>
        <!-- Gold collars & spiral band -->
        <rect x="54" y="-23" width="14" height="46" rx="4" fill="url(#gold)" stroke="#1A173B" stroke-width="4"/>
        <rect x="176" y="-22" width="14" height="44" rx="4" fill="url(#gold)" stroke="#1A173B" stroke-width="4"/>
        <path d="M 88,-18 L 116,18 M 126,-18 L 154,18" stroke="url(#gold)" stroke-width="6" stroke-linecap="round"/>
        <!-- Glowing Gemini star finial at top-right -->
        {gemini_star_svg(214, 0, 38, rot=45, stroke_w=3.8, glow=True)}
        <!-- Tip sparkle -->
        {mini_sparkle_svg(6, -24, 11, fill="#FFF6C4", stroke="#1A173B", sw=2.2)}
      </g>
    </g>'''


def svg_08_unavailable() -> str:
    # Crisp, unmistakable deep-indigo + champagne-gold + blue-purple cat-ear prohibition icon
    # Open center keeps edges razor-sharp at 32px without obscuring any character face.
    return f'''
    <g filter="url(#drop)">
      <!-- Blue-purple pink-lined Gemini cat ears perched atop the ring -->
      <g transform="translate(128,58)">
        <path d="M -54,18 Q -64,-20 -40,-38 Q -16,-14 -6,12 Z" fill="url(#earFur)" stroke="#FFFFFF" stroke-width="11" stroke-linejoin="round"/>
        <path d="M -54,18 Q -64,-20 -40,-38 Q -16,-14 -6,12 Z" fill="url(#earFur)" stroke="#1A173B" stroke-width="5" stroke-linejoin="round"/>
        <path d="M -45,12 Q -50,-10 -38,-23 Q -23,-9 -16,10 Z" fill="url(#earPink)"/>
        <path d="M 54,18 Q 64,-20 40,-38 Q 16,-14 6,12 Z" fill="url(#earFur)" stroke="#FFFFFF" stroke-width="11" stroke-linejoin="round"/>
        <path d="M 54,18 Q 64,-20 40,-38 Q 16,-14 6,12 Z" fill="url(#earFur)" stroke="#1A173B" stroke-width="5" stroke-linejoin="round"/>
        <path d="M 45,12 Q 50,-10 38,-23 Q 23,-9 16,10 Z" fill="url(#earPink)"/>
      </g>
      <!-- Outer white contrast ring halo (open transparent center) -->
      <circle cx="128" cy="136" r="78" fill="none" stroke="#FFFFFF" stroke-width="38"/>
      <!-- Minimal starlight glints tucked cleanly in open upper-right & lower-left quadrants -->
      {mini_sparkle_svg(160, 102, 11, fill="#FFF6C4", stroke="#1A173B", sw=2.0)}
      {mini_sparkle_svg(96, 170, 9.5, fill="#B8F0FF", stroke="#1A173B", sw=2.0)}
      <!-- Diagonal crimson-magenta warning slash behind outer gold rim join -->
      <line x1="76" y1="84" x2="180" y2="188" stroke="#FFFFFF" stroke-width="31" stroke-linecap="round"/>
      <line x1="76" y1="84" x2="180" y2="188" stroke="#1A173B" stroke-width="24" stroke-linecap="round"/>
      <line x1="76" y1="84" x2="180" y2="188" stroke="url(#crimson)" stroke-width="15" stroke-linecap="round"/>
      <line x1="84" y1="92" x2="172" y2="180" stroke="#FFB3CC" stroke-width="3" stroke-linecap="round" opacity="0.7"/>
      <!-- Deep-indigo navy ring body with dark outline -->
      <circle cx="128" cy="136" r="78" fill="none" stroke="#1A173B" stroke-width="28"/>
      <circle cx="128" cy="136" r="78" fill="none" stroke="url(#navyBody)" stroke-width="19"/>
      <!-- Crisp champagne-gold outer & inner bevel trims -->
      <circle cx="128" cy="136" r="87" fill="none" stroke="url(#gold)" stroke-width="4.2"/>
      <circle cx="128" cy="136" r="69" fill="none" stroke="url(#gold)" stroke-width="4.0"/>
    </g>'''


def double_arrow_svg(angle: float) -> str:
    d = (
        "M 0,-108 L 36,-58 L 15,-62 L 15,62 L 36,58 L 0,108 "
        "L -36,58 L -15,62 L -15,-62 L -36,-58 Z"
    )
    return f'''
    <g filter="url(#drop)">
      <g transform="translate(128,128) rotate({angle})">
        <path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="16" stroke-linejoin="round"/>
        <path d="{d}" fill="url(#navyBody)" stroke="#1A173B" stroke-width="8" stroke-linejoin="round"/>
        <!-- Faceted left light plane -->
        <polygon points="0,-96 -26,-56 -11,-59 -11,59 -26,56 0,96" fill="#4C479C" opacity="0.62"/>
        <!-- Champagne gold spine & chevrons -->
        <line x1="0" y1="-82" x2="0" y2="82" stroke="url(#gold)" stroke-width="7" stroke-linecap="round"/>
        <path d="M -20,-60 L 0,-90 L 20,-60" fill="none" stroke="url(#gold)" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
        <path d="M -20,60 L 0,90 L 20,60" fill="none" stroke="url(#gold)" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
        <!-- Center iridescent Gemini star -->
        {gemini_star_svg(0, 0, 29, rot=-angle, stroke_w=3.2, glow=True)}
      </g>
    </g>'''


def svg_13_move() -> str:
    arms = []
    for angle in (0, 90, 180, 270):
        arms.append(f'''
        <g transform="translate(128,128) rotate({angle})">
          <path d="M 0,-108 L 32,-64 L 13,-67 L 13,-24 L -13,-24 L -13,-67 L -32,-64 Z" fill="none" stroke="#FFFFFF" stroke-width="15" stroke-linejoin="round"/>
          <path d="M 0,-108 L 32,-64 L 13,-67 L 13,-24 L -13,-24 L -13,-67 L -32,-64 Z" fill="url(#navyBody)" stroke="#1A173B" stroke-width="7.5" stroke-linejoin="round"/>
          <path d="M -18,-66 L 0,-92 L 18,-66" fill="none" stroke="url(#gold)" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>
          <line x1="0" y1="-86" x2="0" y2="-32" stroke="url(#gold)" stroke-width="5" stroke-linecap="round"/>
        </g>''')
    return f'''
    <g filter="url(#drop)">
      {''.join(arms)}
      {gemini_star_svg(128, 128, 34, rot=0, stroke_w=3.6, glow=True)}
    </g>'''


def svg_14_alternate() -> str:
    # Upright ornate pointer with exact tip at (128, 16) [hotspot (32,4) on 64x64]
    d = "M 128,16 L 194,132 L 152,124 L 152,216 L 128,234 L 104,216 L 104,124 L 62,132 Z"
    return f'''
    <g filter="url(#drop)">
      <!-- Little cat ears flanking the shaft guard -->
      {cat_ear_pair_svg(128, 178, scale=1.45, rot=180)}
      <path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="17" stroke-linejoin="round"/>
      <path d="{d}" fill="url(#navyBody)" stroke="#1A173B" stroke-width="8.5" stroke-linejoin="round"/>
      <!-- Faceted left light highlight -->
      <polygon points="128,28 128,224 110,210 110,118 74,124" fill="#4E49A1" opacity="0.65"/>
      <!-- Champagne gold frame bevel -->
      <path d="M 128,34 L 180,124 L 144,117 L 144,210 L 128,222 L 112,210 L 112,117 L 76,124 Z" fill="none" stroke="url(#gold)" stroke-width="5.5" stroke-linejoin="round"/>
      <!-- Center Gemini star gem -->
      {gemini_star_svg(128, 124, 30, rot=0, stroke_w=3.4, glow=True)}
      <circle cx="128" cy="24" r="4" fill="#FFFFFF" opacity="0.9"/>
    </g>'''


def glove_hand_base_svg() -> str:
    """Clean pointing white anime glove + navy-gold Gemini frilled cuff.
    Index fingertip lands accurately at (64, 16) [hotspot (16,4) on 64x64].
    """
    hand_path = (
        "M 50,112 L 50,32 Q 50,16 64,16 Q 78,16 78,32 L 78,86 "
        "Q 90,74 102,84 Q 108,88 108,96 "
        "Q 120,84 134,94 Q 140,99 140,108 "
        "Q 152,98 164,110 Q 170,118 166,136 "
        "L 158,172 Q 150,192 128,196 L 74,196 Q 52,190 36,158 "
        "L 20,128 Q 14,114 26,108 Q 38,104 48,120 Z"
    )
    return f'''
      <!-- Hand silhouette -->
      <path d="{hand_path}" fill="none" stroke="#FFFFFF" stroke-width="15" stroke-linejoin="round" stroke-linecap="round"/>
      <path d="{hand_path}" fill="url(#gloveGrad)" stroke="#1A173B" stroke-width="7.5" stroke-linejoin="round" stroke-linecap="round"/>
      <!-- Knuckle crease lines -->
      <path d="M 78,94 L 78,118 M 108,100 L 108,124 M 138,112 L 136,132" stroke="#9B8FD1" stroke-width="4" stroke-linecap="round"/>
      <path d="M 64,138 Q 98,130 132,144" fill="none" stroke="#C5BBE8" stroke-width="3.5" stroke-linecap="round"/>

      <!-- Deep indigo + champagne gold Gemini frilled cuff -->
      <path d="M 62,188 L 152,188 L 158,218 Q 108,232 56,218 Z" fill="url(#navyBody)" stroke="#FFFFFF" stroke-width="10" stroke-linejoin="round"/>
      <path d="M 62,188 L 152,188 L 158,218 Q 108,232 56,218 Z" fill="url(#navyBody)" stroke="#1A173B" stroke-width="6" stroke-linejoin="round"/>
      <path d="M 62,193 Q 108,204 152,193" fill="none" stroke="url(#gold)" stroke-width="5.5" stroke-linecap="round"/>
      <path d="M 60,213 Q 108,225 154,213" fill="none" stroke="url(#gold)" stroke-width="4" stroke-linecap="round"/>
      {mini_sparkle_svg(108, 204, 12, fill="#BFE8FF", stroke="#1A173B", sw=2.2)}
    '''


def svg_15_link(frame: int, total: int = 10) -> str:
    t = frame / total
    wave = math.sin(t * 2 * math.pi)
    star_scale = 0.88 + 0.24 * wave
    star_rot = wave * 16.0
    tail_wag = wave * 17.0
    ribbon_sway = wave * 6.0
    bow_star_scale = 0.92 + 0.16 * math.sin(t * 2 * math.pi + math.pi * 0.5)

    return f'''
    <g filter="url(#drop)">
      <!-- Sparkling iridescent Gemini star beside pointing fingertip -->
      <g transform="translate(26,38) rotate({star_rot:.2f}) scale({star_scale:.3f})">
        {gemini_star_svg(0, 0, 22, rot=0, stroke_w=2.8, glow=True)}
      </g>
      {mini_sparkle_svg(100, 30, 12 * star_scale, fill="#FFF6C4", stroke="#1A173B", sw=2.2)}
      <!-- Wagging fluffy blue-purple cat tail behind wrist -->
      <g transform="translate(158,196) rotate({tail_wag - 34:.2f})">
        <image href="{ASSETS['tail']}" x="-8" y="-86" width="118" height="118" preserveAspectRatio="xMidYMid meet"/>
      </g>
      {glove_hand_base_svg()}
      <!-- Shimmering iridescent 4-pointed star ribbon bow anchored neatly at lower-right wrist -->
      <g transform="translate(166,188)">
        <!-- Fluttering ribbon tails -->
        <g transform="rotate({ribbon_sway:.2f})">
          <path d="M -8,8 Q -24,30 -32,48 L -14,42 L -2,16 Z" fill="url(#navyBody)" stroke="#FFFFFF" stroke-width="6" stroke-linejoin="round"/>
          <path d="M -8,8 Q -24,30 -32,48 L -14,42 L -2,16 Z" fill="url(#navyBody)" stroke="#1A173B" stroke-width="3.2" stroke-linejoin="round"/>
          <path d="M 8,8 Q 28,28 38,46 L 20,40 L 4,14 Z" fill="url(#navyBody)" stroke="#FFFFFF" stroke-width="6" stroke-linejoin="round"/>
          <path d="M 8,8 Q 28,28 38,46 L 20,40 L 4,14 Z" fill="url(#navyBody)" stroke="#1A173B" stroke-width="3.2" stroke-linejoin="round"/>
        </g>
        <!-- Crisp ribbon bow loops -->
        <path d="M 0,0 C -18,-22 -48,-18 -46,2 C -44,20 -16,18 0,4 Z" fill="url(#navyBody)" stroke="#FFFFFF" stroke-width="7" stroke-linejoin="round"/>
        <path d="M 0,0 C -18,-22 -48,-18 -46,2 C -44,20 -16,18 0,4 Z" fill="url(#navyBody)" stroke="#1A173B" stroke-width="3.5" stroke-linejoin="round"/>
        <path d="M -10,0 C -22,-11 -36,-9 -35,2 C -34,11 -20,10 -10,3 Z" fill="none" stroke="url(#gold)" stroke-width="2.5"/>
        <path d="M 0,0 C 18,-22 48,-18 46,2 C 44,20 16,18 0,4 Z" fill="url(#navyBody)" stroke="#FFFFFF" stroke-width="7" stroke-linejoin="round"/>
        <path d="M 0,0 C 18,-22 48,-18 46,2 C 44,20 16,18 0,4 Z" fill="url(#navyBody)" stroke="#1A173B" stroke-width="3.5" stroke-linejoin="round"/>
        <path d="M 10,0 C 22,-11 36,-9 35,2 C 34,11 20,10 10,3 Z" fill="none" stroke="url(#gold)" stroke-width="2.5"/>
        <!-- Pulsing iridescent 4-pointed Gemini star knot -->
        <g transform="scale({bow_star_scale:.3f}) rotate({-wave * 8.0:.2f})">
          {gemini_star_svg(0, 2, 26, rot=0, stroke_w=3.2, glow=True)}
        </g>
      </g>
    </g>'''


def svg_16_pin() -> str:
    # Location / Pin Select: Gloved hand + ornate Gemini map pin teardrop at lower-right
    pin_d = (
        "M 184,116 C 154,116 132,138 132,166 "
        "C 132,202 184,238 184,238 "
        "C 184,238 236,202 236,166 "
        "C 236,138 214,116 184,116 Z"
    )
    pin_inner = (
        "M 184,124 C 159,124 140,142 140,166 "
        "C 140,196 184,228 184,228 "
        "C 184,228 228,196 228,166 "
        "C 228,142 209,124 184,124 Z"
    )
    return f'''
    <g filter="url(#drop)">
      {mini_sparkle_svg(100, 30, 11, fill="#FFF6C4", stroke="#1A173B", sw=2.2)}
      {glove_hand_base_svg()}
      <!-- Ornate Gemini map location pin -->
      <path d="{pin_d}" fill="none" stroke="#FFFFFF" stroke-width="15" stroke-linejoin="round"/>
      <path d="{pin_d}" fill="url(#navyBody)" stroke="#1A173B" stroke-width="7.5" stroke-linejoin="round"/>
      <path d="{pin_inner}" fill="none" stroke="url(#gold)" stroke-width="4.5" stroke-linejoin="round"/>
      <!-- Glowing circular socket + iridescent 4-pointed Gemini star -->
      <circle cx="184" cy="164" r="29" fill="#1C1940" stroke="url(#gold)" stroke-width="4.5"/>
      {gemini_star_svg(184, 164, 24, rot=0, stroke_w=2.8, glow=True)}
    </g>'''


def svg_17_person() -> str:
    # Person Select: Gloved hand + circular gold-rimmed Gemini-chan medallion with cat-ear crown notches
    return f'''
    <g filter="url(#drop)">
      {mini_sparkle_svg(100, 30, 11, fill="#FFF6C4", stroke="#1A173B", sw=2.2)}
      {glove_hand_base_svg()}
      <!-- Tiny cat-ear crown notches above medallion -->
      <g transform="translate(184,132)">
        <path d="M -32,8 Q -38,-14 -24,-24 Q -10,-10 -6,6 Z" fill="url(#earFur)" stroke="#FFFFFF" stroke-width="8" stroke-linejoin="round"/>
        <path d="M -32,8 Q -38,-14 -24,-24 Q -10,-10 -6,6 Z" fill="url(#earFur)" stroke="#1A173B" stroke-width="4" stroke-linejoin="round"/>
        <path d="M -26,5 Q -29,-8 -22,-15 Q -15,-7 -12,4 Z" fill="url(#earPink)"/>
        <path d="M 32,8 Q 38,-14 24,-24 Q 10,-10 6,6 Z" fill="url(#earFur)" stroke="#FFFFFF" stroke-width="8" stroke-linejoin="round"/>
        <path d="M 32,8 Q 38,-14 24,-24 Q 10,-10 6,6 Z" fill="url(#earFur)" stroke="#1A173B" stroke-width="4" stroke-linejoin="round"/>
        <path d="M 26,5 Q 29,-8 22,-15 Q 15,-7 12,4 Z" fill="url(#earPink)"/>
      </g>
      <!-- Circular gold-framed contact/person medallion -->
      <circle cx="184" cy="182" r="54" fill="#FFFFFF"/>
      <circle cx="184" cy="182" r="50" fill="url(#navyLight)" stroke="#1A173B" stroke-width="5.5"/>
      <g clip-path="url(#circleClipPerson)">
        <image href="{ASSETS['happy']}" x="131" y="130" width="106" height="106" preserveAspectRatio="xMidYMid meet"/>
      </g>
      <circle cx="184" cy="182" r="46" fill="none" stroke="url(#gold)" stroke-width="6"/>
      <circle cx="184" cy="182" r="50" fill="none" stroke="#1A173B" stroke-width="3.2"/>
      <!-- Tiny sparkle accent on medallion bezel -->
      {mini_sparkle_svg(222, 146, 10, fill="#FFF6C4", stroke="#1A173B", sw=2.0)}
    </g>'''


# ==============================================================================
# Headless Chrome White + Black Difference Matting Batch Renderer
# ==============================================================================

# Sakura Pink-White theme SVG <defs> override (used when theme="pink")
PINK_DEFS = SHARED_DEFS
for _old, _new in [
    ('stop-color="#4A4596"', 'stop-color="#FFFFFF"'),
    ('stop-color="#282558"', 'stop-color="#FFE4F2"'),
    ('stop-color="#171436"', 'stop-color="#FFAFD7"'),
    ('stop-color="#6963BD"', 'stop-color="#FFF2F8"'),
    ('stop-color="#2D2963"', 'stop-color="#FFC7E4"'),
    ('stop-color="#2A265C"', 'stop-color="#F7BCD9"'),
    ('stop-color="#13102E"', 'stop-color="#D985B4"'),
    ('stop-color="#FFF5CC"', 'stop-color="#FFF8EB"'),
    ('stop-color="#F0CA7B"', 'stop-color="#F7C79E"'),
    ('stop-color="#C99646"', 'stop-color="#D6878B"'),
    ('stop-color="#8C5E26"', 'stop-color="#A65363"'),
    ('stop-color="#FFF6D1"', 'stop-color="#FFF8EC"'),
    ('stop-color="#E5B969"', 'stop-color="#F2BD98"'),
    ('stop-color="#9A6B2F"', 'stop-color="#BA6A77"'),
    ('stop-color="#8B8BE8"', 'stop-color="#FFD0E6"'),
    ('stop-color="#AB94F2"', 'stop-color="#FFA9D3"'),
    ('stop-color="#D89BF2"', 'stop-color="#FFE2F0"'),
    ('stop-color="#FFC2DA"', 'stop-color="#FFF2F7"'),
    ('stop-color="#FFEAF2"', 'stop-color="#FFFFFF"'),
    ('stop-color="#7CE5FF"', 'stop-color="#FF9ED6"'),
    ('stop-color="#96A1FF"', 'stop-color="#FFD6EC"'),
    ('stop-color="#D694FF"', 'stop-color="#C9B0FF"'),
    ('stop-color="#FFA3DF"', 'stop-color="#96EBFF"'),
    ('stop-color="#F1ECFF"', 'stop-color="#FFF5FA"'),
    ('stop-color="#D3C8F2"', 'stop-color="#F7D2E6"'),
    ('flood-color="#141030"', 'flood-color="#5A214B"'),
]:
    PINK_DEFS = PINK_DEFS.replace(_old, _new)


def apply_pink_theme(inner: str) -> str:
    """Recolor inline SVG tokens into Sakura Pink-White with rich plum-rose outline for high contrast."""
    replacements = [
        ("#1A173B", "#3A1030"),
        ("#4F4B9E", "#FFF7FB"),
        ("#231F52", "#F7BEDA"),
        ("#4C479C", "#FFFFFF"),
        ("#4E49A1", "#FFF4FA"),
        ("#524CA8", "#FFFFFF"),
        ("#1C1940", "#FFE9F4"),
        ("#2A2454", "#FFE9F4"),
        ("#2A265A", "#FFE9F4"),
        ("#9B8FD1", "#C482A8"),
        ("#C5BBE8", "#E6B3CF"),
        ("rgba(34,29,74,0.72)", "rgba(255,232,244,0.88)"),
        (ASSETS["tail"], ASSETS["tail_pink"]),
    ]
    out = inner
    for old, new in replacements:
        out = out.replace(old, new)
    return out


def render_svg_batch(svg_contents: List[str], batch_name: str, cols_pairs: int = 5, theme: str = "navy") -> List[Image.Image]:
    """Render a list of 256x256 SVG inner bodies via White+Black difference matting.
    Returns exact anti-aliased RGBA PIL Images (256x256 each).
    """
    n = len(svg_contents)
    rows = math.ceil(n / cols_pairs)
    total_w = cols_pairs * 2 * CELL
    total_h = rows * CELL
    defs = PINK_DEFS if theme == "pink" else SHARED_DEFS

    cells_html = []
    for raw_inner in svg_contents:
        inner = apply_pink_theme(raw_inner) if theme == "pink" else raw_inner
        svg_tag = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{CELL}" height="{CELL}" '
            f'viewBox="0 0 {CELL} {CELL}">{defs}{inner}</svg>'
        )
        cells_html.append(f'<div class="cell white">{svg_tag}</div>')
        cells_html.append(f'<div class="cell black">{svg_tag}</div>')

    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
  html, body {{
    margin: 0; padding: 0; border: 0;
    width: {total_w}px; height: {total_h}px;
    overflow: hidden; background: #00FF00;
  }}
  .grid {{
    display: grid;
    grid-template-columns: repeat({cols_pairs * 2}, {CELL}px);
    grid-auto-rows: {CELL}px;
    width: {total_w}px;
    height: {total_h}px;
  }}
  .cell {{
    width: {CELL}px; height: {CELL}px;
    margin: 0; padding: 0; overflow: hidden;
  }}
  .white {{ background: #FFFFFF; }}
  .black {{ background: #000000; }}
  svg {{ display: block; width: {CELL}px; height: {CELL}px; }}
</style></head>
<body><div class="grid">{''.join(cells_html)}</div></body></html>"""

    tmp_dir = os.path.join(ROOT, "build", f"_tmp_{batch_name}")
    os.makedirs(tmp_dir, exist_ok=True)
    html_path = os.path.join(tmp_dir, "sheet.html")
    png_path = os.path.join(tmp_dir, "sheet.png")
    if os.path.exists(png_path):
        os.remove(png_path)
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  HTML written: {html_path} ({os.path.getsize(html_path)//1024} KB)")

    print(f"Rendering batch '{batch_name}': {n} frames -> {total_w}x{total_h}px ...")
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--force-device-scale-factor=1",
        f"--window-size={total_w},{total_h}",
        f"--screenshot={png_path}",
        f"file:///{html_path.replace(os.sep, '/')}",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    # Wait for Chrome's delegated child process to finish writing the screenshot
    import time
    last_size = -1
    stable = 0
    for _ in range(120):
        if os.path.exists(png_path):
            sz = os.path.getsize(png_path)
            if sz > 0 and sz == last_size:
                stable += 1
                if stable >= 2:
                    break
            else:
                stable = 0
            last_size = sz
        time.sleep(0.25)
    if res.returncode != 0 or not os.path.exists(png_path) or os.path.getsize(png_path) == 0:
        raise RuntimeError(f"Chrome failed on batch {batch_name}: rc={res.returncode}\nstdout={res.stdout}\nstderr={res.stderr}")

    sheet = Image.open(png_path).convert("RGB")
    if sheet.size != (total_w, total_h):
        print(f"  WARN: Screenshot size {sheet.size} != expected {(total_w, total_h)}, cropping/checking...")
    arr = np.array(sheet, dtype=np.float32)

    results = []
    for i in range(n):
        r = i // cols_pairs
        c = i % cols_pairs
        y0 = r * CELL
        xw0 = (c * 2) * CELL
        xb0 = (c * 2 + 1) * CELL

        cw = arr[y0:y0 + CELL, xw0:xw0 + CELL]
        cb = arr[y0:y0 + CELL, xb0:xb0 + CELL]

        # Exact difference matting formula
        diff = np.mean(cw - cb, axis=2)
        alpha = np.clip(1.0 - diff / 255.0, 0.0, 1.0)
        rgb = np.zeros_like(cb)
        mask = alpha > 1e-3
        for ch in range(3):
            rgb[:, :, ch] = np.where(mask, cb[:, :, ch] / np.maximum(alpha, 1e-3), 0.0)
        rgb = np.clip(rgb, 0.0, 255.0)

        rgba = np.zeros((CELL, CELL, 4), dtype=np.uint8)
        rgba[:, :, :3] = np.round(rgb).astype(np.uint8)
        rgba[:, :, 3] = np.round(alpha * 255.0).astype(np.uint8)
        results.append(Image.fromarray(rgba, mode="RGBA"))

    shutil.rmtree(tmp_dir, ignore_errors=True)
    return results


def downsample_multires(img_256: Image.Image, sizes: List[int]) -> Dict[int, Image.Image]:
    """Premultiplied-alpha safe Lanczos downsampling to the requested square sizes."""
    arr = np.array(img_256, dtype=np.float32)
    a = arr[:, :, 3:4] / 255.0
    # Premultiply to eliminate any dark RGB bleed around anti-aliased edges
    prem = np.concatenate([arr[:, :, :3] * a, arr[:, :, 3:4]], axis=2)
    prem_im = Image.fromarray(np.clip(prem, 0, 255).astype(np.uint8), mode="RGBA")

    out = {}
    for sz in sizes:
        res = prem_im.resize((sz, sz), Image.Resampling.LANCZOS)
        rarr = np.array(res, dtype=np.float32)
        ra = rarr[:, :, 3:4] / 255.0
        rgb = np.where(ra > 1e-3, rarr[:, :, :3] / np.maximum(ra, 1e-3), 0.0)
        final = np.concatenate([np.clip(rgb, 0, 255), np.clip(rarr[:, :, 3:4], 0, 255)], axis=2).astype(np.uint8)
        out[sz] = Image.fromarray(final, mode="RGBA")
    return out


def make_hotspots(hx64: int, hy64: int, sizes: List[int]) -> Dict[int, Tuple[int, int]]:
    return {sz: (round(hx64 * sz / 64.0), round(hy64 * sz / 64.0)) for sz in sizes}


def generate_preset(preset_name: str, theme: str, scale: float, out_subdir: str, export_web: bool = False) -> None:
    out_dir = os.path.join(ROOT, out_subdir)
    os.makedirs(out_dir, exist_ok=True)
    preview_dir = os.path.join(ROOT, "build", "frames_preview_pink" if theme == "pink" else "frames_preview")
    web_dir = os.path.join(ROOT, "docs", "web_cursors_pink" if theme == "pink" else "web_cursors")
    if export_web:
        os.makedirs(preview_dir, exist_ok=True)
        os.makedirs(web_dir, exist_ok=True)
    print(f"\n=== Generating preset '{preset_name}' (theme={theme}, scale={scale:.2f}) -> {out_subdir}/ ===")

    # 1. Static 14 cursors batch (32/48/64/96/128px 4K HiDPI)
    static_defs = [
        ("01_normal", 4, 4, svg_01_normal()),
        ("02_help", 4, 4, svg_02_help()),
        ("05_precision", 32, 32, svg_05_precision()),
        ("06_text", 32, 32, svg_06_text()),
        ("07_handwriting", 6, 58, svg_07_handwriting()),
        ("08_unavailable", 32, 32, svg_08_unavailable()),
        ("09_size_ns", 32, 32, double_arrow_svg(0)),
        ("10_size_we", 32, 32, double_arrow_svg(90)),
        ("11_size_nwse", 32, 32, double_arrow_svg(-45)),
        ("12_size_nesw", 32, 32, double_arrow_svg(45)),
        ("13_move", 32, 32, svg_13_move()),
        ("14_alternate", 32, 4, svg_14_alternate()),
        ("16_pin", 16, 4, svg_16_pin()),
        ("17_person", 16, 4, svg_17_person()),
    ]
    static_imgs = render_svg_batch(
        [scale_about(d[3], d[1], d[2], scale) for d in static_defs],
        f"{preset_name}_static",
        cols_pairs=4,
        theme=theme,
    )
    for (name, hx, hy, _), img in zip(static_defs, static_imgs):
        frames = downsample_multires(img, SIZES_CUR)
        if export_web:
            img.save(os.path.join(preview_dir, f"{name}.png"))
            frames[48].save(os.path.join(web_dir, f"{name}.png"))
        out_path = os.path.join(out_dir, f"{name}.cur")
        write_cur(out_path, frames, make_hotspots(hx, hy, SIZES_CUR))
        print(f"  Wrote {name}.cur (5 sizes: {SIZES_CUR})")

    # 2. 01_normal_breathe.ani (8 frames, custom rate chunk: calm 140 jiffies hold + 7x 4-jiffy shimmer)
    nb_rates = [140, 4, 4, 4, 4, 4, 4, 4]
    nb_svgs = [scale_about(svg_01_normal_breathe(i, 8), 4, 4, scale) for i in range(8)]
    nb_imgs = render_svg_batch(nb_svgs, f"{preset_name}_breathe", cols_pairs=4, theme=theme)
    nb_frames = []
    for i, img in enumerate(nb_imgs):
        mr = downsample_multires(img, SIZES_ANI)
        if export_web:
            img.save(os.path.join(preview_dir, f"01_normal_breathe_f{i:02d}.png"))
            mr[48].save(os.path.join(web_dir, f"01_normal_breathe_f{i:02d}.png"))
        nb_frames.append(encode_cur_bytes(mr, make_hotspots(4, 4, SIZES_ANI)))
    write_ani(
        os.path.join(out_dir, "01_normal_breathe.ani"),
        nb_frames,
        jiffies=4,
        rates=nb_rates,
        title="Gemini Normal Breathe",
        author="Gemini Neko Cursors",
    )
    print(f"  Wrote 01_normal_breathe.ani (8 frames, custom rates)")

    # 3. 03_working.ani (12 frames @ 15 fps)
    w_svgs = [scale_about(svg_03_working(i, 12), 4, 4, scale) for i in range(12)]
    w_imgs = render_svg_batch(w_svgs, f"{preset_name}_working", cols_pairs=4, theme=theme)
    w_frames = []
    for i, img in enumerate(w_imgs):
        mr = downsample_multires(img, SIZES_ANI)
        if export_web:
            img.save(os.path.join(preview_dir, f"03_working_f{i:02d}.png"))
            mr[48].save(os.path.join(web_dir, f"03_working_f{i:02d}.png"))
        w_frames.append(encode_cur_bytes(mr, make_hotspots(4, 4, SIZES_ANI)))
    write_ani(
        os.path.join(out_dir, "03_working.ani"),
        w_frames,
        jiffies=4,
        title="Gemini Working",
        author="Gemini Neko Cursors",
    )
    print("  Wrote 03_working.ani (12 frames @ 15fps)")

    # 4. 04_busy.ani (16 frames @ 15 fps)
    b_svgs = [scale_about(svg_04_busy(i, 16), 32, 32, scale) for i in range(16)]
    b_imgs = render_svg_batch(b_svgs, f"{preset_name}_busy", cols_pairs=4, theme=theme)
    b_frames = []
    for i, img in enumerate(b_imgs):
        mr = downsample_multires(img, SIZES_ANI)
        if export_web:
            img.save(os.path.join(preview_dir, f"04_busy_f{i:02d}.png"))
            mr[48].save(os.path.join(web_dir, f"04_busy_f{i:02d}.png"))
        b_frames.append(encode_cur_bytes(mr, make_hotspots(32, 32, SIZES_ANI)))
    write_ani(
        os.path.join(out_dir, "04_busy.ani"),
        b_frames,
        jiffies=4,
        title="Gemini Busy",
        author="Gemini Neko Cursors",
    )
    print("  Wrote 04_busy.ani (16 frames @ 15fps)")

    # 5. 15_link.ani (10 frames @ 12 fps)
    l_svgs = [scale_about(svg_15_link(i, 10), 16, 4, scale) for i in range(10)]
    l_imgs = render_svg_batch(l_svgs, f"{preset_name}_link", cols_pairs=5, theme=theme)
    l_frames = []
    for i, img in enumerate(l_imgs):
        mr = downsample_multires(img, SIZES_ANI)
        if export_web:
            img.save(os.path.join(preview_dir, f"15_link_f{i:02d}.png"))
            mr[48].save(os.path.join(web_dir, f"15_link_f{i:02d}.png"))
        l_frames.append(encode_cur_bytes(mr, make_hotspots(16, 4, SIZES_ANI)))
    write_ani(
        os.path.join(out_dir, "15_link.ani"),
        l_frames,
        jiffies=5,
        title="Gemini Link",
        author="Gemini Neko Cursors",
    )
    print("  Wrote 15_link.ani (10 frames @ 12fps)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Gemini Neko Cursors (multi-res 4K HiDPI, Navy & Pink themes)")
    parser.add_argument(
        "--preset",
        choices=["standard", "mini", "large", "pink", "pink_mini", "pink_large", "navy_all", "pink_all", "all"],
        default="all",
        help="Preset size/theme to generate (default: all)",
    )
    args = parser.parse_args()

    if args.preset == "all":
        targets = list(PRESETS.keys())
    elif args.preset == "navy_all":
        targets = ["standard", "mini", "large"]
    elif args.preset == "pink_all":
        targets = ["pink", "pink_mini", "pink_large"]
    else:
        targets = [args.preset]

    for p in targets:
        theme, sc, subdir = PRESETS[p]
        generate_preset(p, theme, sc, subdir, export_web=(p in ("standard", "pink")))

    print("\nALL REQUESTED PRESETS GENERATED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
