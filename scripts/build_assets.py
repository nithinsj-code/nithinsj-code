"""Generate Nithin S J's profile SVGs in GitHub light and dark themes.

Standard library only. Writes to assets/:
  - banner-light.svg / banner-dark.svg
  - capabilities-light.svg / capabilities-dark.svg
  - pipeline-light.svg / pipeline-dark.svg
"""

from __future__ import annotations

import os
from xml.sax.saxutils import escape

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

DARK = {
    "name": "dark",
    "bg": "#0d1117",
    "surface": "#161b22",
    "dot": "#21262d",
    "border": "#30363d",
    "text": "#e6edf3",
    "muted": "#8b949e",
    "accent": "#14b8a6",
    "accent_soft": "#0d9488",
    "accent_dim": "#0f2e2c",
    "warn": "#f59e0b",
    "warn_dim": "#2c2210",
    "ok": "#2ea043",
    "ok_dim": "#122819",
}

LIGHT = {
    "name": "light",
    "bg": "#ffffff",
    "surface": "#f6f8fa",
    "dot": "#e5e9ee",
    "border": "#d0d7de",
    "text": "#1f2328",
    "muted": "#59636e",
    "accent": "#0d9488",
    "accent_soft": "#14b8a6",
    "accent_dim": "#e6f7f5",
    "warn": "#b45309",
    "warn_dim": "#fef3c7",
    "ok": "#1a7f37",
    "ok_dim": "#dafbe1",
}

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = 'ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace'

PHRASES = [
    "voice-first AI built for real barriers",
    "dual-LLM apps that ship fast and recover cleanly",
    "honest ML baselines over flashy numbers",
    "solo builder from schema to deployed product",
]

CHIPS = ["Python", "TypeScript", "Next.js", "FastAPI", "Supabase", "PyTorch"]


def _dot_bg(parts: list[str], w: int, h: int, pal: dict[str, str], step: int = 28) -> None:
    parts.append(f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="{pal["bg"]}" stroke="{pal["border"]}" stroke-width="1"/>')
    parts.append(f'<defs><pattern id="dots-{pal["name"]}" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
                 f'<circle cx="2" cy="2" r="1.2" fill="{pal["dot"]}"/></pattern></defs>')
    parts.append(f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="9" fill="url(#dots-{pal["name"]})" opacity="0.9"/>')


def build_banner(pal: dict[str, str]) -> str:
    w, h = 1000, 276
    p: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="Nithin S J — Full-stack AI product builder">'
    ]
    _dot_bg(p, w, h, pal)

    # Top thin teal accent bar
    p.append(f'<rect x="36" y="0" width="120" height="3" rx="1.5" fill="{pal["accent"]}"/>')

    # Original animated right-side artwork: concentric sonar + live voice waveform bars
    cx, cy = 838, 138
    for idx, (r_base, r_end, dur, delay) in enumerate([(44, 96, 4.2, 0.0), (44, 96, 4.2, 1.4), (44, 96, 4.2, 2.8)]):
        p.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r_base}" fill="none" stroke="{pal["accent"]}" stroke-width="1.2" opacity="0.35">'
            f'<animate attributeName="r" values="{r_base};{r_end}" dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.38;0.0" dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/>'
            f'</circle>'
        )

    p.append(f'<circle cx="{cx}" cy="{cy}" r="48" fill="{pal["accent_dim"]}" stroke="{pal["accent"]}" stroke-width="1.5" opacity="0.92"/>')

    # 13 animated waveform bars inside & around the resonance dial
    bar_heights = [16, 28, 42, 24, 52, 66, 38, 60, 46, 26, 40, 22, 14]
    bar_w = 4
    gap = 4
    total_bw = len(bar_heights) * bar_w + (len(bar_heights) - 1) * gap
    bx0 = cx - total_bw / 2
    for i, bh in enumerate(bar_heights):
        bx = bx0 + i * (bar_w + gap)
        min_h = max(8, bh // 3)
        max_h = min(74, int(bh * 1.12))
        y_min = cy - min_h / 2
        y_max = cy - max_h / 2
        dur = 1.15 + (i % 5) * 0.24
        begin = (i * 0.13) % 1.4
        bar_color = pal["accent"] if 3 <= i <= 9 else pal["accent_soft"]
        p.append(
            f'<rect x="{bx:.1f}" y="{y_max:.1f}" width="{bar_w}" height="{max_h}" rx="2" fill="{bar_color}">'
            f'<animate attributeName="height" values="{min_h};{max_h};{min_h}" dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{y_min:.1f};{y_max:.1f};{y_min:.1f}" dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
            f'</rect>'
        )

    # Small orbiting status node on subtle ring
    p.append(f'<circle cx="{cx}" cy="{cy}" r="74" fill="none" stroke="{pal["border"]}" stroke-width="1" stroke-dasharray="3 6"/>')
    p.append(
        f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" '
        f'dur="18s" repeatCount="indefinite"/>'
        f'<circle cx="{cx + 74}" cy="{cy}" r="3.5" fill="{pal["accent"]}"/></g>'
    )

    # Left typography
    p.append(f'<text x="48" y="84" font-family="{FONT_SANS}" font-size="46" font-weight="700" '
             f'letter-spacing="-0.8" fill="{pal["text"]}">Nithin S J</text>')
    p.append(f'<rect x="48" y="98" width="0" height="3" rx="1.5" fill="{pal["accent"]}">'
             f'<animate attributeName="width" values="0;92" dur="0.7s" fill="freeze"/></rect>')

    # Status line
    p.append(f'<circle cx="53" cy="126" r="3.8" fill="{pal["accent"]}">'
             f'<animate attributeName="opacity" values="1;0.3;1" dur="2.2s" repeatCount="indefinite"/></circle>')
    p.append(f'<text x="66" y="130" font-family="{FONT_MONO}" font-size="11.5" letter-spacing="1.2" '
             f'fill="{pal["muted"]}">B.TECH AI &amp; DATA SCIENCE  ·  FULL-STACK AI BUILDER</text>')

    # Rotating typed lines using pure SVG SMIL + clipPath
    tx, ty = 48, 174
    ch_w = 8.45
    prompt = "› "
    prompt_w = 18
    slot = 4.6
    type_dur = 2.0
    hold_end = 4.2
    cycle = slot * len(PHRASES)

    for i, phrase in enumerate(PHRASES):
        n = len(phrase)
        s = (i * slot) / cycle
        he = (i * slot + hold_end) / cycle
        if i == 0:
            ov, ok = ["1", "0", "0"], ["0", f"{he:.4f}", "1"]
        else:
            ov, ok = ["0", "1", "0", "0"], ["0", f"{s:.4f}", f"{he:.4f}", "1"]
        kt = ["0", f"{s:.4f}"]
        vv = ["0", f"{prompt_w:.1f}"]
        for j in range(1, n + 1):
            kt.append(f"{s + (j / n) * (type_dur / cycle):.4f}")
            vv.append(f"{prompt_w + j * ch_w:.1f}")
        kt.append("1")
        vv.append(f"{prompt_w + n * ch_w:.1f}")

        clip_id = f"bclip-{pal['name']}-{i}"
        p.append(
            f'<clipPath id="{clip_id}"><rect x="{tx}" y="{ty - 17}" width="0" height="26">'
            f'<animate attributeName="width" values="{";".join(vv)}" keyTimes="{";".join(kt)}" '
            f'calcMode="discrete" dur="{cycle:.1f}s" repeatCount="indefinite"/></rect></clipPath>'
        )
        p.append(
            f'<g><animate attributeName="opacity" values="{";".join(ov)}" keyTimes="{";".join(ok)}" '
            f'calcMode="discrete" dur="{cycle:.1f}s" repeatCount="indefinite"/>'
            f'<g clip-path="url(#{clip_id})" font-family="{FONT_MONO}" font-size="14">'
            f'<text x="{tx}" y="{ty}" fill="{pal["accent"]}" font-weight="700">{prompt}</text>'
            f'<text x="{tx + prompt_w}" y="{ty}" fill="{pal["text"]}">{escape(phrase)}</text></g>'
            f'<rect y="{ty - 13}" width="7" height="16" rx="1" fill="{pal["accent"]}" x="{tx + prompt_w}">'
            f'<animate attributeName="x" values="{";".join(f"{tx + float(v):.1f}" for v in vv)}" '
            f'keyTimes="{";".join(kt)}" calcMode="discrete" dur="{cycle:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="1;1;0;1" dur="0.95s" repeatCount="indefinite"/></rect>'
            f'</g>'
        )

    # Tech chips row
    cx_chip = 48
    cy_chip = 206
    for i, chip in enumerate(CHIPS):
        cw = int(len(chip) * 7.2 + 22)
        p.append(
            f'<g opacity="0"><animate attributeName="opacity" values="0;1" dur="0.45s" '
            f'begin="{0.5 + i * 0.1:.2f}s" fill="freeze"/>'
            f'<rect x="{cx_chip}" y="{cy_chip}" width="{cw}" height="24" rx="6" '
            f'fill="{pal["surface"]}" stroke="{pal["border"]}" stroke-width="1"/>'
            f'<text x="{cx_chip + cw / 2:.1f}" y="{cy_chip + 16}" text-anchor="middle" '
            f'font-family="{FONT_MONO}" font-size="11" fill="{pal["muted"]}">{escape(chip)}</text></g>'
        )
        cx_chip += cw + 8

    p.append("</svg>")
    return "\n".join(p)


def build_capabilities(pal: dict[str, str]) -> str:
    w, h = 1000, 290
    domains = [
        ("LLM Apps & Agents", "Dual-LLM routing, RAG,", "voice-style rewriting", "Pitch2Scale · draftrex"),
        ("Voice AI", "Tamil/EN speech-only,", "retry & read-back flow", "JustSpeak"),
        ("Computer Vision", "16-bit X-ray study,", "Grad-CAM & calibration", "wrist-fracture · naturo"),
        ("Full-Stack Web", "Next.js & React apps,", "maps, timers, realtime", "waitwise · sadhurangam"),
        ("Backend & Data", "FastAPI, Supabase RLS,", "Postgres & validation", "doc-genius · prep4future"),
    ]

    p: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="Capability map across five areas tied to real repositories">'
    ]
    _dot_bg(p, w, h, pal)

    p.append(f'<text x="36" y="38" font-family="{FONT_MONO}" font-size="11" letter-spacing="1.4" '
             f'fill="{pal["accent"]}" font-weight="700">CAPABILITY MAP</text>')
    p.append(f'<text x="{w - 36}" y="38" text-anchor="end" font-family="{FONT_MONO}" font-size="11" '
             f'fill="{pal["muted"]}">each area anchored to a shipped repo</text>')

    pad = 36
    gap = 14
    card_w = (w - 2 * pad - 4 * gap) / 5
    card_y = 60
    card_h = 166
    spine_y = 250

    # Horizontal spine linking all 5 domains
    x_first = pad + card_w / 2
    x_last = w - pad - card_w / 2
    p.append(f'<line x1="{x_first:.1f}" y1="{spine_y}" x2="{x_last:.1f}" y2="{spine_y}" '
             f'stroke="{pal["border"]}" stroke-width="2"/>')
    p.append(f'<line x1="{x_first:.1f}" y1="{spine_y}" x2="{x_last:.1f}" y2="{spine_y}" '
             f'stroke="{pal["accent"]}" stroke-width="2" stroke-dasharray="10 14" opacity="0.65">'
             f'<animate attributeName="stroke-dashoffset" from="48" to="0" dur="2.6s" repeatCount="indefinite"/></line>')

    # Traveling signal pulse on the spine
    p.append(
        f'<circle cy="{spine_y}" r="4.5" fill="{pal["accent"]}">'
        f'<animate attributeName="cx" values="{x_first:.1f};{x_last:.1f};{x_first:.1f}" dur="7s" repeatCount="indefinite"/>'
        f'</circle>'
    )

    for i, (title, line1, line2, repo) in enumerate(domains):
        x = pad + i * (card_w + gap)
        cx = x + card_w / 2
        # Card
        p.append(f'<rect x="{x:.1f}" y="{card_y}" width="{card_w:.1f}" height="{card_h}" rx="10" '
                 f'fill="{pal["surface"]}" stroke="{pal["border"]}" stroke-width="1"/>')
        p.append(f'<rect x="{x + 14:.1f}" y="{card_y}" width="{card_w - 28:.1f}" height="3" rx="1.5" fill="{pal["accent"]}"/>')

        # Index tag
        p.append(f'<text x="{x + 14:.1f}" y="{card_y + 26}" font-family="{FONT_MONO}" font-size="10.5" '
                 f'fill="{pal["accent"]}" font-weight="700">0{i + 1}</text>')

        # Title
        p.append(f'<text x="{x + 14:.1f}" y="{card_y + 52}" font-family="{FONT_SANS}" font-size="13.5" '
                 f'font-weight="700" fill="{pal["text"]}">{escape(title)}</text>')

        # Two short lines of description
        p.append(f'<text x="{x + 14:.1f}" y="{card_y + 78}" font-family="{FONT_SANS}" font-size="11.5" '
                 f'fill="{pal["muted"]}">{escape(line1)}</text>')
        p.append(f'<text x="{x + 14:.1f}" y="{card_y + 96}" font-family="{FONT_SANS}" font-size="11.5" '
                 f'fill="{pal["muted"]}">{escape(line2)}</text>')

        # Repo anchor pill
        p.append(f'<rect x="{x + 12:.1f}" y="{card_y + 120}" width="{card_w - 24:.1f}" height="28" rx="6" '
                 f'fill="{pal["accent_dim"]}" stroke="{pal["accent"]}" stroke-width="0.8" opacity="0.95"/>')
        p.append(f'<text x="{cx:.1f}" y="{card_y + 138}" text-anchor="middle" font-family="{FONT_MONO}" '
                 f'font-size="9.0" fill="{pal["text"]}">{escape(repo)}</text>')

        # Connector down to spine
        p.append(f'<line x1="{cx:.1f}" y1="{card_y + card_h}" x2="{cx:.1f}" y2="{spine_y}" '
                 f'stroke="{pal["border"]}" stroke-width="1.5"/>')
        p.append(f'<circle cx="{cx:.1f}" cy="{spine_y}" r="4.5" fill="{pal["bg"]}" stroke="{pal["accent"]}" stroke-width="1.8"/>')

    p.append("</svg>")
    return "\n".join(p)


def build_pipeline(pal: dict[str, str]) -> str:
    w, h = 1000, 316
    p: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="JustSpeak conversation state machine with mishear retry loop">'
    ]
    _dot_bg(p, w, h, pal)

    # Defs for arrowheads
    p.append(
        f'<defs>'
        f'<marker id="arr-{pal["name"]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 9 5 L 0 9 z" fill="{pal["accent"]}"/></marker>'
        f'<marker id="arrw-{pal["name"]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 9 5 L 0 9 z" fill="{pal["warn"]}"/></marker>'
        f'<marker id="arro-{pal["name"]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 9 5 L 0 9 z" fill="{pal["ok"]}"/></marker>'
        f'</defs>'
    )

    p.append(f'<text x="36" y="38" font-family="{FONT_MONO}" font-size="11" letter-spacing="1.4" '
             f'fill="{pal["accent"]}" font-weight="700">JUSTSPEAK STATE MACHINE</text>')
    p.append(f'<text x="{w - 36}" y="38" text-anchor="end" font-family="{FONT_MONO}" font-size="11" '
             f'fill="{pal["muted"]}">backend/services/state_machine.py  ·  MAX_RETRIES = 3</text>')

    states = [
        ("GREETING", "Tamil / EN", "welcome audio"),
        ("INTENT", "raw transcript", "regex deny check"),
        ("SLOT_FILLING", "extract slot", "Gemini STT + NLU"),
        ("CONFIRM", "read back", "yes / no / repeat"),
        ("SUBMIT", "save row", "Supabase Postgres"),
        ("DONE", "speak ref #", "voice complete"),
    ]

    pad = 36
    gap = 20
    bw = (w - 2 * pad - 5 * gap) / 6
    by = 78
    bh = 76

    centers_x: list[float] = []
    for i, (label, sub1, sub2) in enumerate(states):
        x = pad + i * (bw + gap)
        cx = x + bw / 2
        centers_x.append(cx)
        is_end = i == len(states) - 1
        stroke = pal["ok"] if is_end else (pal["accent"] if i in (2, 3) else pal["border"])
        fill = pal["ok_dim"] if is_end else (pal["accent_dim"] if i == 2 else pal["surface"])
        p.append(f'<rect x="{x:.1f}" y="{by}" width="{bw:.1f}" height="{bh}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>')
        p.append(f'<text x="{cx:.1f}" y="{by + 27}" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.2" font-weight="700" fill="{pal["text"]}">{label}</text>')
        p.append(f'<text x="{cx:.1f}" y="{by + 46}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{pal["muted"]}">{sub1}</text>')
        p.append(f'<text x="{cx:.1f}" y="{by + 62}" text-anchor="middle" font-family="{FONT_SANS}" font-size="10" fill="{pal["muted"]}">{sub2}</text>')

        if i < len(states) - 1:
            x1 = x + bw + 2
            x2 = x + bw + gap - 3
            p.append(f'<line x1="{x1:.1f}" y1="{by + bh / 2:.1f}" x2="{x2:.1f}" y2="{by + bh / 2:.1f}" '
                     f'stroke="{pal["accent"]}" stroke-width="1.6" marker-end="url(#arr-{pal["name"]})"/>')

    # Traveling highlight pulse along main flow
    main_y = by + bh / 2
    p.append(
        f'<circle cy="{main_y:.1f}" r="4" fill="{pal["accent"]}" opacity="0.9">'
        f'<animate attributeName="cx" values="{centers_x[0]:.1f};{centers_x[1]:.1f};{centers_x[2]:.1f};{centers_x[3]:.1f};{centers_x[4]:.1f};{centers_x[5]:.1f}" '
        f'dur="6s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;1;1;1;1;0" dur="6s" repeatCount="indefinite"/>'
        f'</circle>'
    )

    # Mishear / Retry loop beneath SLOT_FILLING (state index 2)
    sf_x = pad + 2 * (bw + gap)
    sf_cx = sf_x + bw / 2
    loop_box_w = 248
    loop_box_h = 68
    loop_box_x = sf_cx - loop_box_w / 2
    loop_box_y = 202

    # Dashed path down from SLOT_FILLING right side into retry box, and back up left side
    down_x = sf_cx + 38
    up_x = sf_cx - 38
    p.append(f'<path d="M {down_x:.1f} {by + bh} L {down_x:.1f} {loop_box_y - 3}" '
             f'stroke="{pal["warn"]}" stroke-width="1.6" stroke-dasharray="4 4" fill="none" '
             f'marker-end="url(#arrw-{pal["name"]})"/>')
    p.append(f'<path d="M {up_x:.1f} {loop_box_y} L {up_x:.1f} {by + bh + 4}" '
             f'stroke="{pal["warn"]}" stroke-width="1.6" stroke-dasharray="4 4" fill="none" '
             f'marker-end="url(#arrw-{pal["name"]})"/>')

    p.append(f'<rect x="{loop_box_x:.1f}" y="{loop_box_y}" width="{loop_box_w}" height="{loop_box_h}" rx="9" '
             f'fill="{pal["warn_dim"]}" stroke="{pal["warn"]}" stroke-width="1.3"/>')
    p.append(f'<text x="{sf_cx:.1f}" y="{loop_box_y + 22}" text-anchor="middle" font-family="{FONT_MONO}" '
             f'font-size="10.8" font-weight="700" fill="{pal["warn"]}">MISHEAR / LOW CONFIDENCE</text>')
    p.append(f'<text x="{sf_cx:.1f}" y="{loop_box_y + 40}" text-anchor="middle" font-family="{FONT_SANS}" '
             f'font-size="10.8" fill="{pal["text"]}">attempts &lt; 3: re-ask in Tamil / EN</text>')
    p.append(f'<text x="{sf_cx:.1f}" y="{loop_box_y + 56}" text-anchor="middle" font-family="{FONT_SANS}" '
             f'font-size="10.5" fill="{pal["muted"]}">attempts &gt;= 3: offer to skip &amp; advance</text>')

    # Small side label on arrows
    p.append(f'<text x="{down_x + 8:.1f}" y="{by + bh + 28}" font-family="{FONT_MONO}" font-size="9.5" fill="{pal["warn"]}">unclear</text>')
    p.append(f'<text x="{up_x - 8:.1f}" y="{by + bh + 28}" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{pal["warn"]}">retry</text>')

    # Confirmation correction branch beneath CONFIRM (state index 3)
    cf_cx = centers_x[3]
    cf_box_w = 212
    cf_box_h = 56
    cf_box_x = cf_cx + 16
    cf_box_y = 208
    p.append(f'<path d="M {cf_cx:.1f} {by + bh} L {cf_cx:.1f} {cf_box_y + cf_box_h / 2} L {cf_box_x - 3:.1f} {cf_box_y + cf_box_h / 2}" '
             f'stroke="{pal["accent"]}" stroke-width="1.4" stroke-dasharray="4 4" fill="none" '
             f'marker-end="url(#arr-{pal["name"]})"/>')
    p.append(f'<rect x="{cf_box_x:.1f}" y="{cf_box_y}" width="{cf_box_w}" height="{cf_box_h}" rx="9" '
             f'fill="{pal["surface"]}" stroke="{pal["border"]}" stroke-width="1.2"/>')
    p.append(f'<text x="{cf_box_x + cf_box_w / 2:.1f}" y="{cf_box_y + 23}" text-anchor="middle" '
             f'font-family="{FONT_MONO}" font-size="10.2" font-weight="700" fill="{pal["text"]}">REPEAT OR CORRECT</text>')
    p.append(f'<text x="{cf_box_x + cf_box_w / 2:.1f}" y="{cf_box_y + 42}" text-anchor="middle" '
             f'font-family="{FONT_SANS}" font-size="10.5" fill="{pal["muted"]}">update field &amp; read back again</text>')

    # Bottom footer caption
    p.append(f'<text x="36" y="294" font-family="{FONT_MONO}" font-size="10" fill="{pal["muted"]}">'
             f'Mid-flow correction keywords also let a caller jump back and update any earlier slot without restarting.</text>')

    p.append("</svg>")
    return "\n".join(p)


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    builders = {
        "banner": build_banner,
        "capabilities": build_capabilities,
        "pipeline": build_pipeline,
    }
    for name, fn in builders.items():
        for pal in (LIGHT, DARK):
            out_path = os.path.join(OUT_DIR, f"{name}-{pal['name']}.svg")
            content = fn(pal)
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(content + "\n")
            print(f"Wrote {out_path} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
