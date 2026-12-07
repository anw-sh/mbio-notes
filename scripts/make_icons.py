"""Custom 16x16 badge icons for badges.css. Run it, then paste icons.css into badges.css."""
from urllib.parse import quote

S = 'fill="none" stroke="#000" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"'
F = 'fill="#000"'
# Virus genomes: horizontal strands with four vertical bases of different lengths.
# Strands use a 1-unit line (as Bootstrap Icons, e.g. the BSL shield); bases are thinner.
SV = 'fill="none" stroke="#000" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"'
SB = 'fill="none" stroke="#000" stroke-width=".75" stroke-linecap="round"'
DS_STRANDS = "M1.5 3.5H14.5M1.5 12.5H14.5"
DS_PAIRS = "M2.2 12.5V9M2.2 7V3.5M5.4 12.5V10.3M5.4 8.3V3.5M8.6 12.5V7.4M8.6 5.4V3.5"
SS_TOP, SS_TOP_BASES = "M1.5 3.5H14.5", "M2.2 3.5V12.5M5.4 3.5V8M8.6 3.5V10.8"   # strand on top
SS_BOT, SS_BOT_BASES = "M1.5 12.5H14.5", "M13.8 12.5V3.5M10.6 12.5V8M7.4 12.5V5.2"  # strand at bottom


def genome(strands, bases, u=None):
    """Strands (1 unit), bases (0.75) and an optional U (1 unit, for legibility)."""
    out = f'<path d="{strands}" {SV}/><path d="{bases}" {SB}/>'
    return out + (f'<path d="{u}" {SV}/>' if u else "")

def U(cx, cy, w=2.8, h=3.4):
    """Upright letter U (uracil) centred on (cx, cy)."""
    x, y = cx - w / 2, cy - h / 2
    return f"M{x} {y}V{y + h - w / 2}a{w / 2} {w / 2} 0 0 0 {w} 0V{y}"

DASH = 'fill="none" stroke="#000" stroke-width="1" stroke-dasharray="1.3 1.3" stroke-linecap="round"'
FILL = 'fill="#000"'
TUBE = f'<path d="M5.5 1.5V12a2.5 2.5 0 0 0 5 0V1.5" {SV}/>'   # thioglycolate tube (oxygen icons)


def dots(pts, r=.7):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" {FILL}/>' for x, y in pts)


def rod(x, w):
    return f'<rect x="{x}" y="5.8" width="{w}" height="4.4" rx="2.2" {SV}/>'


ICONS = {
    # yeast: budding cell with nucleus, bud on the upper left
    "yeast": f'<ellipse cx="9.6" cy="9.8" rx="4.4" ry="4.8" {SV}/><circle cx="4.7" cy="4.4" r="2.4" {SV}/>'
             f'<circle cx="10.2" cy="10.4" r="1.3" fill="#000"/>',
    # mould: Aspergillus conidial head (stalk, vesicle, ring of conidia)
    "mould": f'<path d="M8 15V8.6M4.6 7.6A3.6 3.6 0 0 1 11.4 7.6" {SV}/>'
             f'<g fill="#000"><circle cx="3.4" cy="5.6" r=".9"/><circle cx="5.2" cy="3.2" r=".9"/>'
             f'<circle cx="8" cy="2.2" r=".9"/><circle cx="10.8" cy="3.2" r=".9"/><circle cx="12.6" cy="5.6" r=".9"/></g>',
    # dimorphic: yeast cell beside a hypha with a spore head (the two forms)
    "dimorphic": f'<circle cx="4.2" cy="10.6" r="2.9" {SV}/><path d="M8.8 14H14.6M11.7 14V7.4" {SV}/>'
                 f'<circle cx="11.7" cy="5.2" r="2.1" {SV}/>',
    # viruses: genome strands; RNA icons have a "U" (uracil) as one base
    "dsdna": genome(DS_STRANDS, DS_PAIRS + "M12.4 12.5V9.6M12.4 7.6V3.5"),
    "dsrna": genome(DS_STRANDS, DS_PAIRS + "M12.4 12.5V11M12.4 5V3.5", U(12.4, 8)),
    "ssdna": genome(SS_TOP, SS_TOP_BASES + "M12.4 3.5V7.2"),
    "ssrna-pos": genome(SS_TOP, SS_TOP_BASES + "M12.4 3.5V5.2", U(12.4, 9.7)),
    "ssrna-neg": genome(SS_BOT, SS_BOT_BASES + "M3.6 12.5V10.8", U(3.6, 6.3)),
    # optional tags: other groups
    "archaea": f'<rect x="2.5" y="2.5" width="11" height="11" rx="3" {SV}/><circle cx="8" cy="8" r="1.3" {FILL}/>',
    "protozoa": f'<path d="M8 2.5C10.5 2.5 11 4.6 12.8 5.2S14.6 8.6 13.4 10.2 12 13.6 9.2 13.4 5 14.4 3.6 12.4 1.4 9.6 2.4 7.4 5.4 2.5 8 2.5Z" {SV}/>'
                f'<circle cx="7.6" cy="8.4" r="1.6" {SV}/>',
    "alga": f'<ellipse cx="8" cy="10" rx="4" ry="4.4" {SV}/><path d="M7 5.8C6 3.8 4.6 2.6 2.8 2.2M9 5.8C10 3.8 11.4 2.6 13.2 2.2M5.4 10.4A2.6 2.6 0 0 0 10.6 10.4" {SV}/>'
            f'<circle cx="10.4" cy="8" r=".7" {FILL}/>',
    "prion": f'<path d="M2 4.2H11.6L4.4 8H12.6L5.4 11.8H14" {SV}/>',
    # biochemical properties
    "test-tube": f'<path d="M5.6 1.5H10.4M6.6 1.5V12.2a1.4 1.4 0 0 0 2.8 0V1.5M6.6 7.6H9.4" {SV}/>',
    "haem-alpha": f'<circle cx="8" cy="8" r="2.2" {FILL}/><circle cx="8" cy="8" r="5.6" {DASH}/>',
    "haem-beta": f'<circle cx="8" cy="8" r="2.2" {FILL}/><circle cx="8" cy="8" r="5.8" {SV}/>',
    "haem-gamma": f'<circle cx="8" cy="8" r="2.6" {FILL}/>',
    "spore": f'<rect x="2" y="5.4" width="12" height="5.2" rx="2.6" {SV}/><ellipse cx="11.2" cy="8" rx="1.5" ry="1.7" {FILL}/>',
    "capsule": rod(3.6, 8.8) + f'<rect x="1.6" y="3.8" width="12.8" height="8.4" rx="4.2" {DASH}/>',
    "motile": rod(6, 8.6) + f'<path d="M6 8C5.2 6.6 4.4 9.4 3.6 8S2 6.6 1.2 8" {SV}/>',
    "non-motile": rod(3, 10),
    # oxygen requirement: where growth appears in a thioglycolate tube
    "o2-aerobe": TUBE + dots([(7, 3), (9, 3), (8, 4.3)]),
    "o2-anaerobe": TUBE + dots([(7, 11.4), (9, 11.4), (8, 12.8)]),
    "o2-facultative": TUBE + dots([(7, 3), (9, 3), (8, 4.3), (7.2, 7.4), (8.8, 9.8), (8, 12.6)]),
    "o2-microaerophile": TUBE + dots([(6.9, 5.8), (8, 5.8), (9.1, 5.8)]),
    "o2-aerotolerant": TUBE + dots([(8, 3.4), (8, 6.3), (8, 9.2), (8, 12.1)]),
}

def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16">{body}</svg>'

if __name__ == "__main__":
    css = []
    for name, body in ICONS.items():
        open(f"{name}.svg", "w").write(svg(body) + "\n")
        css.append(f'.mb-i-{name} {{ --i: url("data:image/svg+xml,{quote(svg(body), safe="")}"); }}')
    open("icons.css", "w").write("\n".join(css) + "\n")
    print("\n".join(css)[:300])
