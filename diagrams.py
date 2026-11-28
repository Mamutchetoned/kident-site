"""Tooth cross-section diagrams built from switchable layers.

diagram({"decay", "anesthesia"}) -> inline SVG string. Colours come from CSS
custom properties (--enamel, --dentin, ...) defined on the page.
"""

# viewBox 0 0 200 220; crown on top, roots down into the bone
MOLAR = ("M60 44C60 26 78 20 100 26C122 20 140 26 140 44L140 104C140 122 136 142 132 170"
         "C129 192 124 206 117 206C109 206 109 182 106 156C105 146 95 146 94 156"
         "C91 182 91 206 83 206C76 206 71 192 68 170C64 142 60 122 60 104Z")
MOLAR_ENAMEL = ("M58 46C58 24 78 16 100 22C122 16 142 24 142 46L141 108C138 112 134 112 132 108L132 50"
                "C132 36 118 32 100 36C82 32 68 36 68 50L68 108C66 112 62 112 59 108Z")
MOLAR_PULP = "M82 62C82 54 90 52 100 56C110 52 118 54 118 62L118 96C118 104 112 108 108 112L92 112C88 108 82 104 82 96Z"
MOLAR_CANALS = ["M92 110C90 140 88 172 85 200", "M108 110C110 140 112 172 115 200"]

SINGLE = ("M72 30C72 18 86 14 100 16C114 14 128 18 128 30L130 104C130 130 120 170 108 204"
          "C104 212 96 212 92 204C80 170 70 130 70 104Z")
SINGLE_ENAMEL = ("M70 32C70 16 86 10 100 12C114 10 130 16 130 32L130 108C128 112 124 112 122 108L122 36"
                 "C122 26 112 22 100 24C88 22 78 26 78 36L78 108C76 112 72 112 70 108Z")
SINGLE_PULP = "M90 44C90 38 110 38 110 44L106 104L94 104Z"
SINGLE_CANALS = ["M100 100L100 202"]

STUMP = ("M70 58C70 48 84 44 100 46C116 44 130 48 130 58L136 104C138 122 136 142 132 170"
         "C129 192 124 206 117 206C109 206 109 182 106 156C105 146 95 146 94 156"
         "C91 182 91 206 83 206C76 206 71 192 68 170C64 142 62 122 64 104Z")
CAP = ("M58 46C58 24 78 16 100 22C122 16 142 24 142 46L141 110L134 110L130 58"
       "C130 48 116 44 100 46C84 44 70 48 70 58L66 110L59 110Z")
CAP_INNER = "M66 110L70 58C70 48 84 44 100 46C116 44 130 48 130 58L134 110"
IMPLANT_CROWN = "M60 44C60 26 78 20 100 26C122 20 140 26 140 44L136 100C128 108 72 108 64 100Z"

DECAY = "M74 34C70 44 74 58 86 60C94 60 96 48 92 38C88 30 78 28 74 34Z"
DECAY_BIG = "M66 40C62 56 72 78 94 76C110 74 114 50 106 36C98 24 76 22 66 40Z"
ACCESS = "M88 22L112 22L114 64L86 64Z"

SOCKET = ("M61 118L139 118C138 140 135 150 132 170C129 192 124 206 117 206C109 206 109 182 106 156"
          "C105 146 95 146 94 156C91 182 91 206 83 206C76 206 71 192 68 170C65 150 62 140 61 118Z")
GUM_L = "M0 110C28 106 50 110 64 120L62 150L0 150Z"
GUM_R = "M200 110C172 106 150 110 136 120L138 150L200 150Z"
GUM_L_POCKET = "M0 124C24 120 44 124 54 132L56 152L0 152Z"
GUM_FULL = "M0 112C60 104 140 104 200 112L200 152L0 152Z"


def _p(d, fill, extra=""):
    return f'<path d="{d}" fill="var({fill})" {extra}/>'


def _tooth(kind, o):
    if kind == "single":
        outer, enamel, pulp, canals = SINGLE, SINGLE_ENAMEL, SINGLE_PULP, SINGLE_CANALS
    else:
        outer, enamel, pulp, canals = MOLAR, MOLAR_ENAMEL, MOLAR_PULP, MOLAR_CANALS
    s = []
    ink = 'stroke="var(--ink)" stroke-width="1.6"'
    if "prep" in o:
        s.append(_p(STUMP, "--dentin", ink))
    else:
        s.append(_p(outer, "--dentin", ink))
        s.append(_p(enamel, "--enamel", 'stroke="var(--ink)" stroke-width="1"'))
        if "stain" in o:
            s.append(_p(enamel, "--stain", 'opacity=".55"'))
    pulp_fill = "--gp" if "canals_filled" in o else ("--inflamed" if "inflamed" in o else "--pulp")
    s.append(_p(pulp if "prep" not in o else "M86 70C86 62 114 62 114 70L114 98C114 104 108 110 104 112L96 112C92 110 86 104 86 98Z", pulp_fill))
    for c in canals:
        s.append(f'<path d="{c}" stroke="var({pulp_fill})" stroke-width="{6 if "canals_filled" in o else 5}" stroke-linecap="round" fill="none"/>')
    if "apex" in o:
        s.append(f'<circle cx="{100 if kind == "single" else 85}" cy="{206 if kind == "single" else 204}" r="9" fill="var(--decay)" opacity=".45"/>')
    if "decay" in o:
        s.append(_p(DECAY, "--decay"))
    if "decay_big" in o:
        s.append(_p(DECAY_BIG, "--decay"))
    if "cavity" in o:
        s.append(_p(DECAY, "--bg", 'stroke="var(--ink)" stroke-dasharray="3 3"'))
    if "filling" in o:
        s.append(_p(DECAY, "--mat", 'stroke="var(--ink)" stroke-width="1.2"'))
    if "access" in o:
        s.append(_p(ACCESS, "--bg", 'stroke="var(--ink)" stroke-dasharray="3 3"'))
    if "seal_top" in o:
        s.append(_p(ACCESS if kind != "single" else "M90 12L110 12L110 44L90 44Z", "--mat", 'stroke="var(--ink)" stroke-width="1.2"'))
    if "file" in o:
        s.append('<rect x="91" y="-4" width="18" height="16" rx="3" fill="var(--accent)"/>')
        tip = "M100 12L100 200" if kind == "single" else "M100 12C96 60 92 120 87 196"
        s.append(f'<path d="{tip}" stroke="var(--metal-d)" stroke-width="2.4" fill="none"/>')
    if "fissure" in o:
        s.append('<path d="M92 22L100 42L108 22" stroke="var(--decay)" stroke-width="2.2" fill="none"/>')
    if "sealant" in o:
        s.append(_p("M76 26C86 32 94 36 100 32C106 36 114 32 124 26L124 20C112 16 106 24 100 22C94 24 88 16 76 20Z",
                    "--mat", 'stroke="var(--ink)" stroke-width="1"'))
    if "fluoride" in o:
        s.append(f'<path d="{enamel}" fill="none" stroke="var(--fluor)" stroke-width="5" opacity=".85"/>')
    if "gel" in o:
        s.append(f'<path d="{enamel}" fill="none" stroke="var(--gel)" stroke-width="7" opacity=".8"/>')
    if "white" in o:
        s.append(_p(enamel, "--porcelain"))
    if "tartar" in o or "tartar_deep" in o:
        s.append(_p("M60 100C53 103 52 118 60 124C65 118 65 106 60 100Z", "--tartar"))
        s.append(_p("M140 100C147 103 148 118 140 124C135 118 135 106 140 100Z", "--tartar"))
    if "tartar_deep" in o:
        s.append(_p("M62 118C56 124 56 140 64 146C68 138 66 126 62 118Z", "--tartar"))
    if "prep" in o and any(k in o for k in ("crown_pfm", "crown_zr")):
        s.append(_p(CAP, "--zr" if "crown_zr" in o else "--porcelain", 'stroke="var(--ink)" stroke-width="1.4"'))
        if "crown_pfm" in o:
            s.append(f'<path d="{CAP_INNER}" stroke="var(--metal)" stroke-width="3.5" fill="none"/>')
    if "impression" in o:
        s.append(_p("M50 -2L150 -2L150 64C150 76 50 76 50 64Z", "--putty", 'opacity=".75" stroke="var(--ink)" stroke-width="1"'))
    return "".join(s)


def _bud():
    return ('<path d="M80 186C80 176 90 172 100 175C110 172 120 176 120 186L120 206C110 212 90 212 80 206Z" '
            'fill="var(--enamel)" stroke="var(--ink)" stroke-width="1.4"/>'
            '<path d="M88 190C88 184 112 184 112 190L112 204C104 207 96 207 88 204Z" fill="var(--dentin)"/>')


def _implant(o):
    s = ['<path d="M88 112L112 112L110 196C108 205 92 205 90 196Z" fill="var(--metal)" stroke="var(--ink)" stroke-width="1.4"/>']
    for y in range(120, 196, 9):
        s.append(f'<path d="M85 {y}L115 {y + 4}" stroke="var(--metal-d)" stroke-width="2"/>')
    if "abutment" in o:
        s.append('<rect x="92" y="88" width="16" height="26" rx="2" fill="var(--metal)" stroke="var(--ink)" stroke-width="1.2"/>')
    if "implant_crown" in o:
        s.append(_p(IMPLANT_CROWN, "--porcelain", 'stroke="var(--ink)" stroke-width="1.6"'))
    return "".join(s)


def _tools(o):
    s = []
    if "anesthesia" in o:
        s.append('<path d="M6 176L40 152" stroke="var(--ink)" stroke-width="9" stroke-linecap="round"/>'
                 '<path d="M8 175L36 155" stroke="var(--bg)" stroke-width="4" stroke-linecap="round"/>'
                 '<path d="M42 151L60 138" stroke="var(--metal-d)" stroke-width="2"/>')
    if "mirror" in o:
        s.append('<path d="M196 -2L162 34" stroke="var(--metal-d)" stroke-width="4" stroke-linecap="round"/>'
                 '<circle cx="154" cy="42" r="13" fill="var(--mirror)" stroke="var(--ink)" stroke-width="2"/>')
    if "probe" in o:
        s.append('<path d="M10 -2L62 34C68 38 70 30 66 28" stroke="var(--metal-d)" stroke-width="3" fill="none" stroke-linecap="round"/>')
    if "scaler" in o:
        s.append('<path d="M4 20L54 98C58 104 62 104 62 98" stroke="var(--metal-d)" stroke-width="3.4" fill="none" stroke-linecap="round"/>'
                 '<path d="M66 92l6-6M68 102l8-2M64 84l4-7" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/>')
    if "curette" in o:
        s.append('<path d="M14 0L58 122C60 128 66 128 64 122" stroke="var(--metal-d)" stroke-width="3.4" fill="none" stroke-linecap="round"/>')
    if "airflow" in o:
        s.append('<path d="M196 4L160 28" stroke="var(--metal-d)" stroke-width="6" stroke-linecap="round"/>')
        for x, y in ((150, 34), (146, 42), (154, 44), (142, 30), (148, 50)):
            s.append(f'<circle cx="{x}" cy="{y}" r="2" fill="var(--light)"/>')
    if "light" in o:
        s.append('<rect x="76" y="-6" width="48" height="10" rx="4" fill="var(--ink)"/>'
                 '<path d="M84 6L70 18M100 6V18M116 6L130 18" stroke="var(--light)" stroke-width="3" stroke-linecap="round"/>')
    if "tray" in o:
        s.append('<path d="M50 112L50 44C50 16 78 6 100 12C122 6 150 16 150 44L150 112" fill="var(--tray)" fill-opacity=".14" '
                 'stroke="var(--tray)" stroke-width="3.5"/>')
    if "guard" in o:
        s.append('<path d="M36 110C46 108 56 110 64 116M164 110C154 108 144 110 136 116" stroke="var(--light)" stroke-width="6" stroke-linecap="round" fill="none"/>')
    if "clean" in o or "white" in o:
        for x, y in ((160, 30), (40, 34), (150, 70)):
            s.append(f'<path d="M{x} {y - 9}v18M{x - 9} {y}h18" stroke="var(--accent)" stroke-width="2.6" stroke-linecap="round"/>')
    if "brush" in o:
        s.append('<rect x="146" y="14" width="62" height="10" rx="5" transform="rotate(-30 146 14)" fill="var(--accent)"/>'
                 '<path d="M140 30l4 8M146 26l4 8M152 22l4 8" stroke="var(--ink)" stroke-width="2"/>')
    if "mark" in o:
        s.append('<circle cx="84" cy="46" r="24" fill="none" stroke="var(--accent)" stroke-width="2.6" stroke-dasharray="5 4"/>')
    if "sensor" in o:
        s.append('<rect x="150" y="56" width="10" height="74" rx="3" fill="var(--ink)"/>')
    if "arrow_up" in o:
        s.append('<path d="M172 120V40m-10 10 10-10 10 10" stroke="var(--accent)" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    if "incision" in o:
        s.append('<path d="M40 110C70 102 130 102 160 110" stroke="var(--inflamed)" stroke-width="2.4" stroke-dasharray="6 4" fill="none"/>')
    if "suture" in o:
        for x in (70, 100, 130):
            s.append(f'<path d="M{x - 6} 100l12 12M{x + 6} 100l-12 12" stroke="var(--ink)" stroke-width="2"/>')
    return "".join(s)


def jaw(o):
    s = ['<path d="M30 190C30 90 60 36 100 36C140 36 170 90 170 190L140 190C140 110 126 70 100 70C74 70 60 110 60 190Z" '
         'fill="var(--gum)" stroke="var(--ink)" stroke-width="1.6"/>']
    if "impression" in o:
        s.append('<path d="M22 196C22 80 56 24 100 24C144 24 178 80 178 196" fill="none" stroke="var(--putty)" stroke-width="16" opacity=".75"/>')
    if "denture" in o or "try" in o:
        import math
        dash = 'stroke-dasharray="2 2"' if "try" in o else ""
        for i in range(14):
            a = math.pi * (1 - i / 13)
            x, y = 100 + 55 * math.cos(a), 168 - 118 * math.sin(a)
            s.append(f'<rect x="{x - 8:.1f}" y="{y - 8:.1f}" width="16" height="16" rx="6" fill="var(--porcelain)" '
                     f'stroke="var(--ink)" stroke-width="1.2" {dash}/>')
    if "clean" in o:
        s.append(_tools({"clean"}))
    return "".join(s)


XRAY_VARS = ("--enamel:#F4F7FA;--dentin:#AEB8C2;--pulp:#2A3640;--inflamed:#2A3640;--bone:#5E6B76;--gum:#3A4752;"
             "--decay:#1B242C;--mat:#FFFFFF;--gp:#FFFFFF;--bg:#1B242C;--ink:#0E151B")


def diagram(opts, label=""):
    o = set(opts)
    style = f' style="{XRAY_VARS}"' if "xray" in o else ""
    s = [f'<svg viewBox="0 -8 200 228" role="img" aria-label="{label}" class="dg"{style}>']
    if "xray" in o:
        s.append('<rect x="0" y="-8" width="200" height="228" rx="10" fill="#1B242C"/>')
    if "jaw" in o:
        s.append(jaw(o))
        s.append("</svg>")
        return "".join(s)
    s.append('<rect x="0" y="138" width="200" height="82" fill="var(--bone)"/>')
    for x, y in ((20, 170), (46, 196), (160, 176), (182, 204), (30, 210), (150, 206)):
        s.append(f'<circle cx="{x}" cy="{y}" r="3" fill="var(--ink)" opacity=".08"/>')
    if "socket" in o:
        s.append(_p(SOCKET, "--clot", 'opacity=".55"'))
    if "bud" in o:
        s.append(_bud())
    if "implant" in o:
        s.append(_implant(o))
    if "tooth" in o or "single" in o or "baby" in o or "prep" in o:
        kind = "single" if "single" in o else "molar"
        tf = ""
        if "baby" in o:
            tf = "translate(30 18) scale(.7)"
        if "lift" in o:
            tf = (tf + " " if tf else "") + "translate(0 -40)"
        if "impacted" in o:
            tf = "translate(20 66) rotate(28 100 110) scale(.8)"
        g = f'<g transform="{tf}">' if tf else "<g>"
        s.append(g + _tooth(kind, o) + "</g>")
    if "impacted" in o or "missing" in o or "healed" in o or "suture" in o:
        s.append(_p(GUM_FULL, "--gum"))
        if "impacted" in o and "suture" not in o:
            s.append(_p(GUM_FULL, "--gum"))
    else:
        s.append(_p(GUM_L_POCKET if "pocket" in o else GUM_L, "--gum-red" if "inflamed_gum" in o else "--gum"))
        s.append(_p(GUM_R, "--gum-red" if "inflamed_gum" in o else "--gum"))
    s.append(_tools(o))
    s.append("</svg>")
    return "".join(s)


ANATOMY_LEGEND = [("--enamel", "Емайл – най-твърдата тъкан в тялото|Enamel – the hardest tissue in the body"),
                  ("--dentin", "Дентин – основата на зъба|Dentin – the bulk of the tooth"),
                  ("--pulp", "Пулпа – нерв и кръвоносни съдове|Pulp – nerve and blood vessels"),
                  ("--gum", "Венец|Gum"),
                  ("--bone", "Челюстна кост|Jawbone")]


def anatomy():
    return diagram({"tooth"}, "")
