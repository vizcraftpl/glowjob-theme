"""Generates every theme format from tokens.json.   Run:  python build.py   (no dependencies)
python build.py --check   only checks that the generated files match tokens.json (exit code 1 if not).

Templates use @name@ for a colour (#RRGGBB), @name/0.4@ for it with alpha in the target's own notation, and
@r:card@ for a radius in px. tk/ has its own generator, tk/make_tk_theme.py; preview/ uses css/.
"""
import json
import re
import sys
from pathlib import Path

CHECK = "--check" in sys.argv
STALE = []

ROOT = Path(__file__).resolve().parent
T = json.loads((ROOT / "tokens.json").read_text(encoding="utf-8"))
C = {k: v["$value"].upper() for k, v in T["color"].items()}
R = {k: int(v["$value"].removesuffix("px")) for k, v in T["radius"].items()}
DATA = [c.upper() for c in T["dataColors"]["$value"]]
NEON = [C["purple"], C["pink"], C["gold"]]
FONTS = {k: v["$value"] for k, v in T["font"].items()}
VERSION = "1.0.0"
HEADER = "GlowJob Theme - generated from tokens.json by build.py, do not edit by hand. Copyright 2026 Vizcraft.pl Jacek Jabłonowski. SPDX-License-Identifier: Apache-2.0"


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def fill(template: str, alpha) -> str:
    """@name@ -> colour, @name/0.25@ -> alpha(colour, 0.25), @r:card@ -> radius."""
    def sub(m):
        key = m.group(1)
        if key.startswith("r:"):
            return str(R[key[2:]])
        if "/" in key:
            name, a = key.split("/")
            return alpha(C[name], float(a))
        return C[key]
    return re.sub(r"@([\w:]+(?:/[\d.]+)?)@", sub, template)


def css_alpha(h, a):
    r, g, b = rgb(h)
    return f"rgb({r} {g} {b} / {a:g})"


def argb(h, a):   # #AARRGGBB (WPF, Qt hex)
    return f"#{round(a * 255):02X}{h[1:]}"


def rgba_hex(h, a):   # #RRGGBBAA (VS Code)
    return f"{h}{round(a * 255):02X}"


def write(rel: str, text: str):
    p = ROOT / rel
    text = text.lstrip("\n")
    if CHECK:
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            STALE.append(rel)
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")
    print("wrote", rel)


def font_stack(name):
    return ", ".join(f'"{f}"' if " " in f else f for f in FONTS[name])


def camel_to_kebab(s):
    return re.sub(r"([A-Z])", lambda m: "-" + m.group(1).lower(), s)


# --------------------------------------------------------------------------------------------------- CSS
def css():
    vars_ = "\n".join(f"  --gj-{camel_to_kebab(k)}: {v};" for k, v in C.items())
    radii = "\n".join(f"  --gj-radius-{k}: {v}px;" for k, v in R.items())
    data = "\n".join(f"  --gj-data-{i + 1}: {c};" for i, c in enumerate(DATA))
    body = fill(CSS_COMPONENTS, css_alpha)
    write("css/glowjob.css", f"""
/* {HEADER}
   Use: <link rel="stylesheet" href="glowjob.css"> and class="gj" on <body> (or any container). */
:root {{
{vars_}
  --gj-neon: linear-gradient(90deg, {NEON[0]} 0%, {NEON[1]} 50%, {NEON[2]} 100%);
{radii}
{data}
  --gj-font: {font_stack("sans")};
  --gj-font-display: {font_stack("display")};
  --gj-font-mono: {font_stack("mono")};
  --gj-glow: 0 0 18px {css_alpha(C["pink"], 0.45)};
  color-scheme: dark;
}}
{body}""")


CSS_COMPONENTS = """
.gj { background: var(--gj-bg); color: var(--gj-text); font-family: var(--gj-font); font-size: 15px; line-height: 1.45;
  accent-color: var(--gj-pink); scrollbar-color: var(--gj-border) transparent; }
.gj ::selection { background: var(--gj-purple); color: #fff; }
.gj h1, .gj h2, .gj h3 { font-family: var(--gj-font-display); font-weight: 600; margin: 0 0 .5em; }
.gj a, .gj-link { color: var(--gj-pink-soft); text-decoration-thickness: 1px; text-underline-offset: 2px; }
.gj-muted { color: var(--gj-muted); }
.gj-dim { color: var(--gj-dim); }
.gj code, .gj pre, .gj-mono { font-family: var(--gj-font-mono); }

/* wordmark: "Glow" gold, "Job" pink, both glowing */
.gj-wordmark { font-family: var(--gj-font-display); font-weight: 700; letter-spacing: -.01em; }
.gj-wordmark .a { color: var(--gj-gold); text-shadow: 0 0 18px @gold/0.7@; }
.gj-wordmark .b { color: var(--gj-pink-soft); text-shadow: 0 0 18px @pink/0.8@; }
.gj-neon-text { background: var(--gj-neon); -webkit-background-clip: text; background-clip: text; color: transparent; }

/* surfaces */
.gj-card { background: var(--gj-panel); border: 1px solid var(--gj-line); border-radius: var(--gj-radius-card); padding: 16px; }
.gj-card > .gj-card-title { font-size: 13px; font-weight: 600; color: var(--gj-muted); margin: 0 0 10px; }
.gj-well { background: var(--gj-deep); border: 1px solid var(--gj-line); border-radius: var(--gj-radius-large); }
.gj-divider { border: 0; border-top: 1px solid var(--gj-line); margin: 16px 0; }

/* buttons */
.gj-btn { appearance: none; display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  font: inherit; font-weight: 500; color: var(--gj-text); background: var(--gj-panel-hi); border: 1px solid var(--gj-line);
  border-radius: var(--gj-radius-control); padding: 8px 16px; cursor: pointer;
  transition: background .15s, border-color .15s, box-shadow .15s, filter .15s; }
.gj-btn:hover { background: var(--gj-panel-top); border-color: var(--gj-border); }
.gj-btn:active { background: var(--gj-card-sel); }
.gj-btn:focus-visible, .gj-input:focus-visible, .gj-tile:focus-visible { outline: 2px solid var(--gj-pink-soft); outline-offset: 2px; }
.gj-btn:disabled { color: var(--gj-dim); background: var(--gj-panel); border-color: var(--gj-line); cursor: not-allowed; }
.gj-btn-primary { color: var(--gj-on-accent); background: var(--gj-neon); border: 0; border-radius: var(--gj-radius-pill);
  font-weight: 700; padding: 10px 22px; box-shadow: var(--gj-glow); text-shadow: 0 1px 6px rgb(0 0 0 / .4); }
.gj-btn-primary:hover { background: var(--gj-neon); filter: brightness(1.08); box-shadow: 0 0 26px @pink/0.6@; }
.gj-btn-primary:active { background: var(--gj-neon); filter: brightness(.95); }
.gj-btn-primary:disabled { background: var(--gj-neon); opacity: .35; box-shadow: none; color: var(--gj-on-accent); }
.gj-btn-ghost { background: transparent; border-color: transparent; color: var(--gj-pink-soft); }
.gj-btn-ghost:hover { background: @pink/0.1@; border-color: transparent; }

/* fields */
.gj-input { appearance: none; font: inherit; color: var(--gj-text); background: var(--gj-deep); border: 1px solid var(--gj-border);
  border-radius: var(--gj-radius-control); padding: 8px 12px; transition: border-color .15s, box-shadow .15s; }
.gj-input::placeholder { color: var(--gj-dim); }
.gj-input:hover { border-color: var(--gj-violet); }
.gj-input:focus { outline: none; border-color: var(--gj-pink); box-shadow: 0 0 0 3px @pink/0.25@; }
.gj-input:disabled { color: var(--gj-dim); border-color: var(--gj-line); }
select.gj-input { padding-right: 32px; background-repeat: no-repeat; background-position: right 12px center;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6'%3E%3Cpath d='M1 1l4 4 4-4' fill='none' stroke='%23B9A3D6' stroke-width='1.5'/%3E%3C/svg%3E"); }
.gj input[type=range], .gj input[type=checkbox], .gj input[type=radio] { accent-color: var(--gj-pink); }

/* selectable tiles (mode cards): neon outline when selected */
.gj-tile { appearance: none; font: inherit; text-align: left; color: var(--gj-text); background: var(--gj-panel-hi);
  border: 1.5px solid transparent; border-radius: var(--gj-radius-tile); padding: 8px 12px; cursor: pointer;
  transition: background .15s; }
.gj-tile:hover { background: var(--gj-panel-top); }
.gj-tile .gj-tile-title { display: block; font-weight: 600; }
.gj-tile .gj-tile-sub { display: block; font-size: 12px; color: var(--gj-muted); }
.gj-tile.is-selected, .gj-tile[aria-pressed="true"], .gj-tile[aria-selected="true"] {
  background: linear-gradient(var(--gj-card-sel), var(--gj-card-sel)) padding-box, var(--gj-neon) border-box; }
.gj-tile.is-selected .gj-tile-sub, .gj-tile[aria-pressed="true"] .gj-tile-sub,
.gj-tile[aria-selected="true"] .gj-tile-sub { color: var(--gj-pink-soft); }
.gj-tile:disabled { color: var(--gj-dim); cursor: not-allowed; }

/* chips, status */
.gj-chip { display: inline-flex; align-items: center; gap: 6px; font-size: 12px; color: var(--gj-muted);
  background: var(--gj-panel-hi); border-radius: var(--gj-radius-pill); padding: 2px 10px; }
.gj-ok { color: var(--gj-ok); } .gj-warn { color: var(--gj-warn); } .gj-err { color: var(--gj-err); }

/* progress */
.gj progress, .gj-progress { appearance: none; width: 100%; height: 6px; border: 0; border-radius: 3px; background: var(--gj-deep); overflow: hidden; }
.gj progress::-webkit-progress-bar { background: var(--gj-deep); border-radius: 3px; }
.gj progress::-webkit-progress-value { background: var(--gj-neon); border-radius: 3px; }
.gj progress::-moz-progress-bar { background: var(--gj-neon); border-radius: 3px; }

/* tables */
.gj-table { border-collapse: collapse; width: 100%; font-size: 14px; }
.gj-table th { text-align: left; font-weight: 600; color: var(--gj-muted); border-bottom: 1px solid var(--gj-border); padding: 8px 10px; }
.gj-table td { border-bottom: 1px solid var(--gj-line); padding: 8px 10px; }
.gj-table tr:hover td { background: var(--gj-panel-hi); }
"""


# --------------------------------------------------------------------------------------------------- SCSS
def scss():
    vs = "\n".join(f"$gj-{camel_to_kebab(k)}: {v} !default;" for k, v in C.items())
    rs = "\n".join(f"$gj-radius-{k}: {v}px !default;" for k, v in R.items())
    cmap = ",\n".join(f'  "{camel_to_kebab(k)}": $gj-{camel_to_kebab(k)}' for k in C)
    write("scss/_glowjob.scss", f"""
// {HEADER}
// Use: @use "glowjob" as gj;  then gj.$gj-pink, @include gj.neon-border(gj.$gj-card-sel), ...
{vs}
{rs}
$gj-neon: linear-gradient(90deg, {NEON[0]} 0%, {NEON[1]} 50%, {NEON[2]} 100%) !default;
$gj-data-colors: ({", ".join(DATA)}) !default;
$gj-font: {font_stack("sans")} !default;
$gj-font-display: {font_stack("display")} !default;
$gj-font-mono: {font_stack("mono")} !default;

$gj-colors: (
{cmap}
) !default;

// neon outline on any rounded box (the selected-tile look)
@mixin neon-border($fill: $gj-card-sel, $width: 1.5px) {{
  border: $width solid transparent;
  background: linear-gradient($fill, $fill) padding-box, $gj-neon border-box;
}}

@mixin card {{
  background: $gj-panel;
  border: 1px solid $gj-line;
  border-radius: $gj-radius-card;
}}

@mixin glow($color: $gj-pink) {{
  box-shadow: 0 0 18px rgba($color, .45);
}}
""")


# --------------------------------------------------------------------------------------------------- Tailwind
def tailwind():
    cols = ",\n".join(f"          '{camel_to_kebab(k)}': '{v}'" for k, v in C.items())
    data = ",\n".join(f"          'data-{i + 1}': '{c}'" for i, c in enumerate(DATA))
    rads = ",\n".join(f"        'gj-{k}': '{v}px'" for k, v in R.items())
    fam = lambda n: "[" + ", ".join(f"'{f}'" for f in FONTS[n]) + "]"
    write("tailwind/glowjob-preset.js", f"""
// {HEADER}
// Tailwind CSS v3:  module.exports = {{ presets: [require('./glowjob-preset.js')], ... }}
// Classes: bg-gj-bg, text-gj-pink, border-gj-line, rounded-gj-card, bg-gj-neon, shadow-gj-glow, font-gj ...
module.exports = {{
  theme: {{
    extend: {{
      colors: {{
        gj: {{
{cols},
{data}
        }}
      }},
      borderRadius: {{
{rads}
      }},
      backgroundImage: {{
        'gj-neon': 'linear-gradient(90deg, {NEON[0]} 0%, {NEON[1]} 50%, {NEON[2]} 100%)'
      }},
      boxShadow: {{
        'gj-glow': '0 0 18px {css_alpha(C["pink"], 0.45)}'
      }},
      fontFamily: {{
        gj: {fam("sans")},
        'gj-display': {fam("display")},
        'gj-mono': {fam("mono")}
      }}
    }}
  }}
}};
""")
    v4c = "\n".join(f"  --color-gj-{camel_to_kebab(k)}: {v};" for k, v in C.items())
    v4d = "\n".join(f"  --color-gj-data-{i + 1}: {c};" for i, c in enumerate(DATA))
    v4r = "\n".join(f"  --radius-gj-{k}: {v}px;" for k, v in R.items())
    write("tailwind/glowjob.css", f"""
/* {HEADER}
   Tailwind CSS v4:  @import "tailwindcss";  @import "./glowjob.css";
   Classes: bg-gj-bg, text-gj-pink, border-gj-line, rounded-gj-card, bg-gj-neon, shadow-gj-glow, font-gj ... */
@theme {{
{v4c}
{v4d}
{v4r}
  --shadow-gj-glow: 0 0 18px {css_alpha(C["pink"], 0.45)};
  --font-gj: {font_stack("sans")};
  --font-gj-display: {font_stack("display")};
  --font-gj-mono: {font_stack("mono")};
}}

@utility bg-gj-neon {{
  background-image: linear-gradient(90deg, {NEON[0]} 0%, {NEON[1]} 50%, {NEON[2]} 100%);
}}
""")


# --------------------------------------------------------------------------------------------------- Power BI
def powerbi():
    solid = lambda c: {"solid": {"color": c}}
    font = "Segoe UI"
    theme = {
        "name": "GlowJob",
        "dataColors": DATA,
        "foreground": C["text"], "foregroundNeutralSecondary": C["muted"], "foregroundNeutralTertiary": C["dim"],
        "background": C["panel"], "backgroundLight": C["panelHi"], "backgroundNeutral": C["line"],
        "backgroundDark": C["deep"],
        "tableAccent": C["pink"], "hyperlink": C["pinkSoft"], "visitedHyperlink": C["violet"],
        "good": C["ok"], "neutral": C["gold"], "bad": C["err"],
        "maximum": C["pink"], "center": C["purple"], "minimum": C["panel"], "null": C["dim"],
        "textClasses": {
            "callout": {"fontSize": 32, "fontFace": "Segoe UI Semibold", "color": C["text"]},
            "title": {"fontSize": 13, "fontFace": "Segoe UI Semibold", "color": C["text"]},
            "header": {"fontSize": 12, "fontFace": "Segoe UI Semibold", "color": C["muted"]},
            "label": {"fontSize": 10, "fontFace": font, "color": C["muted"]},
        },
        "visualStyles": {
            "*": {"*": {
                "background": [{"show": True, "color": solid(C["panel"]), "transparency": 0}],
                "border": [{"show": True, "color": solid(C["line"]), "radius": R["card"]}],
                "dropShadow": [{"show": False}],
                "title": [{"show": True, "fontColor": solid(C["text"]), "background": solid(C["panel"])}],
                "visualHeader": [{"background": solid(C["panel"]), "border": solid(C["line"]),
                                  "foreground": solid(C["muted"]), "transparency": 0}],
                "visualTooltip": [{"titleFontColor": solid(C["muted"]), "valueFontColor": solid(C["text"]),
                                   "background": solid(C["panelHi"])}],
                "categoryAxis": [{"labelColor": solid(C["muted"]), "titleColor": solid(C["muted"]),
                                  "gridlineColor": solid(C["line"])}],
                "valueAxis": [{"labelColor": solid(C["muted"]), "titleColor": solid(C["muted"]),
                               "gridlineColor": solid(C["line"])}],
                "legend": [{"labelColor": solid(C["muted"]), "titleColor": solid(C["muted"])}],
                "labels": [{"color": solid(C["text"])}],
            }},
            "page": {"*": {
                "background": [{"color": solid(C["bg"]), "transparency": 0}],
                "outspace": [{"color": solid(C["deep"]), "transparency": 0}],
            }},
            "tableEx": {"*": {
                "grid": [{"gridHorizontalColor": solid(C["line"]), "gridVerticalColor": solid(C["line"]),
                          "outlineColor": solid(C["border"]), "rowPadding": 4}],
                "columnHeaders": [{"fontColor": solid(C["muted"]), "backColor": solid(C["panel"])}],
                "values": [{"fontColorPrimary": solid(C["text"]), "backColorPrimary": solid(C["panel"]),
                            "fontColorSecondary": solid(C["text"]), "backColorSecondary": solid(C["panelHi"])}],
                "total": [{"fontColor": solid(C["text"]), "backColor": solid(C["cardSel"])}],
            }},
            "slicer": {"*": {
                "items": [{"fontColor": solid(C["text"]), "background": solid(C["panel"])}],
                "header": [{"fontColor": solid(C["muted"])}],
            }},
            "card": {"*": {
                "labels": [{"color": solid(C["text"])}],
                "categoryLabels": [{"color": solid(C["muted"])}],
            }},
            "actionButton": {"*": {
                "fill": [{"show": True, "fillColor": solid(C["pink"]), "transparency": 0}],
                "text": [{"show": True, "fontColor": solid(C["onAccent"])}],
                "outline": [{"show": False}],
            }},
        },
    }
    write("powerbi/GlowJob.json", json.dumps(theme, indent=2) + "\n")


# --------------------------------------------------------------------------------------------------- Jetpack Compose
def compose():
    k = lambda n: f"Color(0xFF{C[n][1:]})"
    vals = "\n".join(f"    val {n[0].upper() + n[1:]} = {k(n)}" for n in C)
    data = ", ".join(f"Color(0xFF{c[1:]})" for c in DATA)
    write("compose/GlowTheme.kt", f"""
// {HEADER}
// Jetpack Compose (Material 3). Copy into your app, change the package, wrap your UI in GlowTheme {{ }}.
package pl.vizcraft.glowjob.theme

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Shapes
import androidx.compose.material3.Text
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Shadow
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.TextUnit
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

/** GlowJob palette: deep purple night, neon pink, gold and violet. */
object Glow {{
{vals}

    /** Chart series colours, in order. */
    val Data = listOf({data})

    /** The logo's neon sweep: purple -> pink -> gold. */
    val Neon = Brush.horizontalGradient(listOf(Purple, Pink, Gold))

    val ControlRadius: Dp = {R["control"]}.dp
    val TileRadius: Dp = {R["tile"]}.dp
    val CardRadius: Dp = {R["card"]}.dp
    val LargeRadius: Dp = {R["large"]}.dp

    val scheme = darkColorScheme(
        primary = Pink, onPrimary = OnAccent,
        primaryContainer = CardSel, onPrimaryContainer = Text,
        secondary = Gold, onSecondary = Color.Black,
        secondaryContainer = CardSelHi, onSecondaryContainer = Color.White,
        tertiary = Violet, onTertiary = Color.White,
        background = Bg, onBackground = Text,
        surface = Panel, onSurface = Text,
        surfaceVariant = PanelHi, onSurfaceVariant = Muted,
        surfaceContainerLowest = Deep, surfaceContainerLow = Panel, surfaceContainer = PanelHi,
        surfaceContainerHigh = PanelHi, surfaceContainerHighest = PanelTop,
        outline = Border, outlineVariant = Line,
        error = Err, onError = Color.Black,
    )

    val shapes = Shapes(
        extraSmall = RoundedCornerShape(ControlRadius), small = RoundedCornerShape(ControlRadius),
        medium = RoundedCornerShape(CardRadius), large = RoundedCornerShape(LargeRadius),
    )
}}

@Composable
fun GlowTheme(content: @Composable () -> Unit) =
    MaterialTheme(colorScheme = Glow.scheme, shapes = Glow.shapes, content = content)

/** Primary action: neon gradient pill with a pink glow. */
@Composable
fun NeonButton(text: String, enabled: Boolean = true, modifier: Modifier = Modifier, onClick: () -> Unit) {{
    val shape = RoundedCornerShape(50)
    Box(modifier
        .alpha(if (enabled) 1f else 0.35f)
        .shadow(if (enabled) 14.dp else 0.dp, shape, ambientColor = Glow.Pink, spotColor = Glow.Pink)
        .clip(shape).background(Glow.Neon)
        .clickable(enabled = enabled, onClick = onClick)
        .padding(horizontal = 22.dp, vertical = 10.dp), contentAlignment = Alignment.Center) {{
        Text(text, color = Glow.OnAccent, fontWeight = FontWeight.Bold, fontSize = 15.sp,
            style = MaterialTheme.typography.labelLarge.copy(shadow = Shadow(Color(0x66000000), blurRadius = 6f)))
    }}
}}

/** The wordmark: "Glow" gold + "Job" pink, each with a soft neon halo. */
@Composable
fun Wordmark(modifier: Modifier = Modifier, fontSize: TextUnit = 21.sp) {{
    Text(buildAnnotatedString {{
        pushStyle(SpanStyle(color = Glow.Gold, shadow = Shadow(Glow.Gold.copy(alpha = 0.7f), blurRadius = 18f)))
        append("Glow"); pop()
        pushStyle(SpanStyle(color = Glow.PinkSoft, shadow = Shadow(Glow.Pink.copy(alpha = 0.8f), blurRadius = 18f)))
        append("Job"); pop()
    }}, fontSize = fontSize, fontWeight = FontWeight.Bold, modifier = modifier)
}}

/** Selectable card (mode / option): deeper fill and neon outline when selected. */
@Composable
fun GlowTile(title: String, subtitle: String, selected: Boolean, modifier: Modifier = Modifier, onClick: () -> Unit) {{
    val shape = RoundedCornerShape(Glow.TileRadius)
    androidx.compose.foundation.layout.Column(modifier
        .clip(shape)
        .background(if (selected) Glow.CardSel else Glow.PanelHi)
        .then(if (selected) Modifier.border(1.5.dp, Glow.Neon, shape) else Modifier)
        .clickable(onClick = onClick)
        .padding(horizontal = 10.dp, vertical = 6.dp)) {{
        Text(title, color = Glow.Text, fontSize = 13.sp, fontWeight = FontWeight.SemiBold, maxLines = 1)
        Text(subtitle, color = if (selected) Glow.PinkSoft else Glow.Muted, fontSize = 11.sp, maxLines = 2)
    }}
}}
""")


# --------------------------------------------------------------------------------------------------- Flutter
def flutter():
    f = lambda n: f"Color(0xFF{C[n][1:]})"
    vals = "\n".join(f"  static const {n} = {f(n)};" for n in C)
    data = ", ".join(f"Color(0xFF{c[1:]})" for c in DATA)
    write("flutter/glowjob_theme.dart", f"""
// {HEADER}
// Flutter (Material 3):  MaterialApp(theme: glowJobTheme(), ...)
import 'package:flutter/material.dart';

/// GlowJob palette: deep purple night, neon pink, gold and violet.
class GlowColors {{
  GlowColors._();
{vals}

  /// Chart series colours, in order.
  static const data = <Color>[{data}];

  /// The logo's neon sweep: purple -> pink -> gold.
  static const neon = LinearGradient(colors: [purple, pink, gold]);

  static const controlRadius = {R["control"]}.0;
  static const tileRadius = {R["tile"]}.0;
  static const cardRadius = {R["card"]}.0;
  static const largeRadius = {R["large"]}.0;
}}

ThemeData glowJobTheme() {{
  final control = RoundedRectangleBorder(borderRadius: BorderRadius.circular(GlowColors.controlRadius));
  final scheme = const ColorScheme(
    brightness: Brightness.dark,
    primary: GlowColors.pink, onPrimary: GlowColors.onAccent,
    primaryContainer: GlowColors.cardSel, onPrimaryContainer: GlowColors.text,
    secondary: GlowColors.gold, onSecondary: Colors.black,
    secondaryContainer: GlowColors.cardSelHi, onSecondaryContainer: Colors.white,
    tertiary: GlowColors.violet, onTertiary: Colors.white,
    error: GlowColors.err, onError: Colors.black,
    surface: GlowColors.panel, onSurface: GlowColors.text, onSurfaceVariant: GlowColors.muted,
    surfaceContainerLowest: GlowColors.deep, surfaceContainerLow: GlowColors.panel,
    surfaceContainer: GlowColors.panelHi, surfaceContainerHigh: GlowColors.panelHi,
    surfaceContainerHighest: GlowColors.panelTop,
    outline: GlowColors.border, outlineVariant: GlowColors.line,
  );
  return ThemeData(
    useMaterial3: true,
    colorScheme: scheme,
    scaffoldBackgroundColor: GlowColors.bg,
    fontFamily: 'Segoe UI Variable Text',
    cardTheme: CardThemeData(
      color: GlowColors.panel,
      elevation: 0,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(GlowColors.cardRadius),
        side: const BorderSide(color: GlowColors.line),
      ),
    ),
    filledButtonTheme: FilledButtonThemeData(style: FilledButton.styleFrom(
      backgroundColor: GlowColors.pink, foregroundColor: GlowColors.onAccent, shape: const StadiumBorder(),
      textStyle: const TextStyle(fontWeight: FontWeight.w700),
    )),
    elevatedButtonTheme: ElevatedButtonThemeData(style: ElevatedButton.styleFrom(
      backgroundColor: GlowColors.panelHi, foregroundColor: GlowColors.text, shape: control, elevation: 0,
    )),
    outlinedButtonTheme: OutlinedButtonThemeData(style: OutlinedButton.styleFrom(
      foregroundColor: GlowColors.text, side: const BorderSide(color: GlowColors.border), shape: control,
    )),
    textButtonTheme: TextButtonThemeData(style: TextButton.styleFrom(foregroundColor: GlowColors.pinkSoft)),
    inputDecorationTheme: InputDecorationTheme(
      filled: true, fillColor: GlowColors.deep,
      hintStyle: const TextStyle(color: GlowColors.dim),
      border: OutlineInputBorder(borderRadius: BorderRadius.circular(GlowColors.controlRadius),
          borderSide: const BorderSide(color: GlowColors.border)),
      enabledBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(GlowColors.controlRadius),
          borderSide: const BorderSide(color: GlowColors.border)),
      focusedBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(GlowColors.controlRadius),
          borderSide: const BorderSide(color: GlowColors.pink, width: 1.5)),
    ),
    dividerColor: GlowColors.line,
    sliderTheme: const SliderThemeData(activeTrackColor: GlowColors.pink, thumbColor: GlowColors.pink,
        inactiveTrackColor: GlowColors.line),
    progressIndicatorTheme: const ProgressIndicatorThemeData(color: GlowColors.pink, linearTrackColor: GlowColors.deep),
    chipTheme: const ChipThemeData(backgroundColor: GlowColors.panelHi, labelStyle: TextStyle(color: GlowColors.muted),
        shape: StadiumBorder()),
    tooltipTheme: TooltipThemeData(decoration: BoxDecoration(color: GlowColors.panelHi,
        borderRadius: BorderRadius.circular(GlowColors.controlRadius)),
        textStyle: const TextStyle(color: GlowColors.text)),
  );
}}

/// Primary action: neon gradient pill with a pink glow.
class NeonButton extends StatelessWidget {{
  const NeonButton({{super.key, required this.label, this.onPressed}});
  final String label;
  final VoidCallback? onPressed;

  @override
  Widget build(BuildContext context) {{
    final enabled = onPressed != null;
    return Opacity(
      opacity: enabled ? 1 : 0.35,
      child: DecoratedBox(
        decoration: BoxDecoration(
          gradient: GlowColors.neon,
          borderRadius: BorderRadius.circular(999),
          boxShadow: enabled ? [BoxShadow(color: GlowColors.pink.withValues(alpha: 0.45), blurRadius: 18)] : null,
        ),
        child: Material(
          type: MaterialType.transparency,
          child: InkWell(
            borderRadius: BorderRadius.circular(999),
            onTap: onPressed,
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 22, vertical: 10),
              child: Text(label, style: const TextStyle(color: GlowColors.onAccent, fontWeight: FontWeight.w700)),
            ),
          ),
        ),
      ),
    );
  }}
}}
""")


# --------------------------------------------------------------------------------------------------- Qt
def _qss_rgba(h, a):
    r, g, b = rgb(h)
    return f"rgba({r}, {g}, {b}, {round(a * 255)})"


QSS = """
QWidget { background: @bg@; color: @text@; font-family: "Segoe UI Variable Text", "Segoe UI", sans-serif; font-size: 10pt;
  selection-background-color: @purple@; selection-color: #FFFFFF; }
QWidget:disabled { color: @dim@; }
QToolTip { background: @panelHi@; color: @text@; border: 1px solid @line@; border-radius: 6px; padding: 4px 8px; }

QGroupBox { background: @panel@; border: 1px solid @line@; border-radius: @r:card@px; margin-top: 14px; padding: 12px 10px 10px 10px; }
QGroupBox::title { subcontrol-origin: margin; subcontrol-position: top left; left: 10px; padding: 0 4px; color: @muted@; }
QFrame[card="true"] { background: @panel@; border: 1px solid @line@; border-radius: @r:card@px; }

QPushButton, QToolButton { background: @panelHi@; color: @text@; border: 1px solid @line@; border-radius: @r:control@px; padding: 6px 16px; }
QPushButton:hover, QToolButton:hover { background: @panelTop@; border-color: @border@; }
QPushButton:pressed, QToolButton:pressed, QPushButton:checked, QToolButton:checked { background: @cardSel@; border-color: @pink@; }
QPushButton:focus { border-color: @pinkSoft@; }
QPushButton:disabled { background: @panel@; color: @dim@; border-color: @line@; }
QPushButton[primary="true"] { color: #FFFFFF; font-weight: bold; border: 0; border-radius: 16px; padding: 8px 22px;
  background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 @purple@, stop:0.5 @pink@, stop:1 @gold@); }
QPushButton[primary="true"]:hover { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 @violet@, stop:0.5 @pinkSoft@, stop:1 @gold@); }
QPushButton[primary="true"]:disabled { background: @cardSel@; color: @dim@; }

QLineEdit, QTextEdit, QPlainTextEdit, QSpinBox, QDoubleSpinBox, QComboBox, QDateEdit, QTimeEdit {
  background: @deep@; color: @text@; border: 1px solid @border@; border-radius: @r:control@px; padding: 5px 8px; }
QLineEdit:hover, QTextEdit:hover, QPlainTextEdit:hover, QSpinBox:hover, QDoubleSpinBox:hover, QComboBox:hover { border-color: @violet@; }
QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus { border-color: @pink@; }
QLineEdit:disabled, QComboBox:disabled { border-color: @line@; }
QComboBox::drop-down { border: 0; width: 26px; }
QComboBox::down-arrow { image: url(glowjob:chevron-down.svg); width: 12px; height: 8px; }
QComboBox QAbstractItemView { background: @panelHi@; border: 1px solid @line@; border-radius: @r:control@px; outline: 0;
  selection-background-color: @cardSel@; padding: 4px; }

QCheckBox, QRadioButton { spacing: 8px; background: transparent; }
QCheckBox::indicator, QRadioButton::indicator { width: 16px; height: 16px; border: 1px solid @border@; background: @deep@; }
QCheckBox::indicator { border-radius: 4px; }
QRadioButton::indicator { border-radius: 8px; }
QCheckBox::indicator:hover, QRadioButton::indicator:hover { border-color: @violet@; }
QCheckBox::indicator:checked { background: @pink@; border-color: @pink@; image: url(glowjob:check.svg); }
QRadioButton::indicator:checked { background: qradialgradient(cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 #FFFFFF, stop:0.35 #FFFFFF, stop:0.45 @pink@, stop:1 @pink@); border-color: @pink@; }

QSlider { background: transparent; }
QSlider::groove:horizontal { height: 4px; background: @line@; border-radius: 2px; }
QSlider::sub-page:horizontal { background: @pink@; border-radius: 2px; }
QSlider::handle:horizontal { width: 16px; height: 16px; margin: -6px 0; border-radius: 8px; background: @pink@; border: 3px solid @panelTop@; }

QProgressBar { background: @deep@; border: 0; border-radius: 4px; height: 8px; text-align: center; color: transparent; }
QProgressBar::chunk { border-radius: 4px; background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 @purple@, stop:0.5 @pink@, stop:1 @gold@); }

QTabWidget::pane { background: @panel@; border: 1px solid @line@; border-radius: @r:card@px; top: -1px; }
QTabBar::tab { background: transparent; color: @muted@; padding: 8px 16px; border: 0; border-bottom: 2px solid transparent; }
QTabBar::tab:hover { color: @text@; }
QTabBar::tab:selected { color: @text@; border-bottom: 2px solid @pink@; }

QListView, QTreeView, QTableView, QListWidget, QTreeWidget, QTableWidget {
  background: @panel@; alternate-background-color: @panelHi@; border: 1px solid @line@; border-radius: @r:control@px;
  gridline-color: @line@; outline: 0; }
QListView::item, QTreeView::item { padding: 4px; border-radius: 6px; }
QListView::item:hover, QTreeView::item:hover { background: @panelHi@; }
QListView::item:selected, QTreeView::item:selected, QTableView::item:selected { background: @cardSel@; color: @text@; }
QHeaderView::section { background: @panel@; color: @muted@; border: 0; border-bottom: 1px solid @border@; padding: 6px 8px; }

QMenuBar { background: @bg@; }
QMenuBar::item:selected { background: @panelHi@; border-radius: 6px; }
QMenu { background: @panelHi@; border: 1px solid @line@; border-radius: @r:control@px; padding: 4px; }
QMenu::item { padding: 6px 24px 6px 12px; border-radius: 6px; }
QMenu::item:selected { background: @cardSel@; }
QMenu::separator { height: 1px; background: @line@; margin: 4px 8px; }

QScrollBar:vertical { background: transparent; width: 10px; margin: 0; }
QScrollBar:horizontal { background: transparent; height: 10px; margin: 0; }
QScrollBar::handle { background: @border@; border-radius: 5px; min-height: 24px; min-width: 24px; }
QScrollBar::handle:hover { background: @violet@; }
QScrollBar::add-line, QScrollBar::sub-line, QScrollBar::add-page, QScrollBar::sub-page { background: none; border: none; width: 0; height: 0; }

QStatusBar { background: @panel@; color: @muted@; }
QLabel[muted="true"] { color: @muted@; background: transparent; }
QLabel { background: transparent; }
"""


def qt_write():
    write("qt/glowjob.qss", f"/* {HEADER}\n   Qt Widgets (PySide/PyQt/C++): app.setStyleSheet(open('glowjob.qss').read())\n"
          "   Icons (checkbox tick, combo arrow): QDir.addSearchPath('glowjob', '<path to>/qt/icons') first\n"
          "   Extras: btn.setProperty('primary', True) for the neon button, frame.setProperty('card', True) */\n"
          + fill(QSS, _qss_rgba))


# --------------------------------------------------------------------------------------------------- WPF
def wpf():
    cols = "\n".join(f'    <Color x:Key="Gj{n[0].upper() + n[1:]}Color">{C[n]}</Color>' for n in C)
    brushes = "\n".join(f'    <SolidColorBrush x:Key="Gj{n[0].upper() + n[1:]}Brush" Color="{{StaticResource Gj{n[0].upper() + n[1:]}Color}}"/>'
                        for n in C)
    write("wpf/GlowJob.xaml", f"""<!-- {HEADER}
     WPF: add to App.xaml  <ResourceDictionary Source="GlowJob.xaml"/>  (inside Application.Resources /
     ResourceDictionary.MergedDictionaries). Implicit styles cover Window, Button, TextBox, ComboBox, CheckBox,
     ProgressBar, ToolTip; keyed: GjPrimaryButton, GjCard (Border), GjTile (ToggleButton), GjMuted (TextBlock). -->
<ResourceDictionary xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
                    xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml">
{cols}
{brushes}
    <LinearGradientBrush x:Key="GjNeonBrush" StartPoint="0,0.5" EndPoint="1,0.5">
        <GradientStop Color="{NEON[0]}" Offset="0"/>
        <GradientStop Color="{NEON[1]}" Offset="0.5"/>
        <GradientStop Color="{NEON[2]}" Offset="1"/>
    </LinearGradientBrush>
    <CornerRadius x:Key="GjControlRadius">{R["control"]}</CornerRadius>
    <CornerRadius x:Key="GjTileRadius">{R["tile"]}</CornerRadius>
    <CornerRadius x:Key="GjCardRadius">{R["card"]}</CornerRadius>
    <FontFamily x:Key="GjFont">Segoe UI Variable Text, Segoe UI</FontFamily>
{fill(WPF_STYLES, argb)}
</ResourceDictionary>
""")


WPF_STYLES = """
    <Style TargetType="Window">
        <Setter Property="Background" Value="{StaticResource GjBgBrush}"/>
        <Setter Property="Foreground" Value="{StaticResource GjTextBrush}"/>
        <Setter Property="FontFamily" Value="{StaticResource GjFont}"/>
        <Setter Property="FontSize" Value="14"/>
    </Style>
    <Style TargetType="TextBlock">
        <Setter Property="Foreground" Value="{StaticResource GjTextBrush}"/>
    </Style>
    <Style x:Key="GjMuted" TargetType="TextBlock">
        <Setter Property="Foreground" Value="{StaticResource GjMutedBrush}"/>
    </Style>
    <Style x:Key="GjCard" TargetType="Border">
        <Setter Property="Background" Value="{StaticResource GjPanelBrush}"/>
        <Setter Property="BorderBrush" Value="{StaticResource GjLineBrush}"/>
        <Setter Property="BorderThickness" Value="1"/>
        <Setter Property="CornerRadius" Value="{StaticResource GjCardRadius}"/>
        <Setter Property="Padding" Value="16"/>
    </Style>

    <Style TargetType="Button">
        <Setter Property="Foreground" Value="{StaticResource GjTextBrush}"/>
        <Setter Property="Background" Value="{StaticResource GjPanelHiBrush}"/>
        <Setter Property="BorderBrush" Value="{StaticResource GjLineBrush}"/>
        <Setter Property="BorderThickness" Value="1"/>
        <Setter Property="Padding" Value="16,7"/>
        <Setter Property="Cursor" Value="Hand"/>
        <Setter Property="FocusVisualStyle" Value="{x:Null}"/>
        <Setter Property="Template">
            <Setter.Value>
                <ControlTemplate TargetType="Button">
                    <Border x:Name="bd" Background="{TemplateBinding Background}" BorderBrush="{TemplateBinding BorderBrush}"
                            BorderThickness="{TemplateBinding BorderThickness}" CornerRadius="{StaticResource GjControlRadius}"
                            Padding="{TemplateBinding Padding}" SnapsToDevicePixels="True">
                        <ContentPresenter HorizontalAlignment="Center" VerticalAlignment="Center"/>
                    </Border>
                    <ControlTemplate.Triggers>
                        <Trigger Property="IsMouseOver" Value="True">
                            <Setter TargetName="bd" Property="Background" Value="{StaticResource GjPanelTopBrush}"/>
                            <Setter TargetName="bd" Property="BorderBrush" Value="{StaticResource GjBorderBrush}"/>
                        </Trigger>
                        <Trigger Property="IsPressed" Value="True">
                            <Setter TargetName="bd" Property="Background" Value="{StaticResource GjCardSelBrush}"/>
                        </Trigger>
                        <Trigger Property="IsKeyboardFocused" Value="True">
                            <Setter TargetName="bd" Property="BorderBrush" Value="{StaticResource GjPinkSoftBrush}"/>
                        </Trigger>
                        <Trigger Property="IsEnabled" Value="False">
                            <Setter TargetName="bd" Property="Background" Value="{StaticResource GjPanelBrush}"/>
                            <Setter Property="Foreground" Value="{StaticResource GjDimBrush}"/>
                        </Trigger>
                    </ControlTemplate.Triggers>
                </ControlTemplate>
            </Setter.Value>
        </Setter>
    </Style>

    <Style x:Key="GjPrimaryButton" TargetType="Button" BasedOn="{StaticResource {x:Type Button}}">
        <Setter Property="Foreground" Value="White"/>
        <Setter Property="FontWeight" Value="Bold"/>
        <Setter Property="Padding" Value="22,9"/>
        <Setter Property="Template">
            <Setter.Value>
                <ControlTemplate TargetType="Button">
                    <Border x:Name="bd" Background="{StaticResource GjNeonBrush}" CornerRadius="18"
                            Padding="{TemplateBinding Padding}" SnapsToDevicePixels="True">
                        <Border.Effect>
                            <DropShadowEffect Color="@pink@" BlurRadius="18" ShadowDepth="0" Opacity="0.55"/>
                        </Border.Effect>
                        <ContentPresenter HorizontalAlignment="Center" VerticalAlignment="Center"/>
                    </Border>
                    <ControlTemplate.Triggers>
                        <Trigger Property="IsMouseOver" Value="True">
                            <Setter TargetName="bd" Property="Opacity" Value="0.92"/>
                        </Trigger>
                        <Trigger Property="IsEnabled" Value="False">
                            <Setter TargetName="bd" Property="Opacity" Value="0.35"/>
                            <Setter TargetName="bd" Property="Effect" Value="{x:Null}"/>
                        </Trigger>
                    </ControlTemplate.Triggers>
                </ControlTemplate>
            </Setter.Value>
        </Setter>
    </Style>

    <!-- selectable card: deeper fill and neon outline when checked -->
    <Style x:Key="GjTile" TargetType="ToggleButton">
        <Setter Property="Foreground" Value="{StaticResource GjTextBrush}"/>
        <Setter Property="Background" Value="{StaticResource GjPanelHiBrush}"/>
        <Setter Property="Padding" Value="12,8"/>
        <Setter Property="Cursor" Value="Hand"/>
        <Setter Property="HorizontalContentAlignment" Value="Left"/>
        <Setter Property="FocusVisualStyle" Value="{x:Null}"/>
        <Setter Property="Template">
            <Setter.Value>
                <ControlTemplate TargetType="ToggleButton">
                    <Border x:Name="bd" Background="{TemplateBinding Background}" BorderThickness="1.5"
                            BorderBrush="Transparent" CornerRadius="{StaticResource GjTileRadius}" Padding="{TemplateBinding Padding}">
                        <ContentPresenter HorizontalAlignment="{TemplateBinding HorizontalContentAlignment}" VerticalAlignment="Center"/>
                    </Border>
                    <ControlTemplate.Triggers>
                        <Trigger Property="IsMouseOver" Value="True">
                            <Setter TargetName="bd" Property="Background" Value="{StaticResource GjPanelTopBrush}"/>
                        </Trigger>
                        <Trigger Property="IsChecked" Value="True">
                            <Setter TargetName="bd" Property="Background" Value="{StaticResource GjCardSelBrush}"/>
                            <Setter TargetName="bd" Property="BorderBrush" Value="{StaticResource GjNeonBrush}"/>
                        </Trigger>
                        <Trigger Property="IsEnabled" Value="False">
                            <Setter Property="Foreground" Value="{StaticResource GjDimBrush}"/>
                        </Trigger>
                    </ControlTemplate.Triggers>
                </ControlTemplate>
            </Setter.Value>
        </Setter>
    </Style>

    <Style TargetType="TextBox">
        <Setter Property="Foreground" Value="{StaticResource GjTextBrush}"/>
        <Setter Property="Background" Value="{StaticResource GjDeepBrush}"/>
        <Setter Property="BorderBrush" Value="{StaticResource GjBorderBrush}"/>
        <Setter Property="CaretBrush" Value="{StaticResource GjPinkBrush}"/>
        <Setter Property="SelectionBrush" Value="{StaticResource GjPurpleBrush}"/>
        <Setter Property="BorderThickness" Value="1"/>
        <Setter Property="Padding" Value="8,6"/>
        <Setter Property="Template">
            <Setter.Value>
                <ControlTemplate TargetType="TextBox">
                    <Border x:Name="bd" Background="{TemplateBinding Background}" BorderBrush="{TemplateBinding BorderBrush}"
                            BorderThickness="{TemplateBinding BorderThickness}" CornerRadius="{StaticResource GjControlRadius}">
                        <ScrollViewer x:Name="PART_ContentHost" Margin="{TemplateBinding Padding}"/>
                    </Border>
                    <ControlTemplate.Triggers>
                        <Trigger Property="IsMouseOver" Value="True">
                            <Setter TargetName="bd" Property="BorderBrush" Value="{StaticResource GjVioletBrush}"/>
                        </Trigger>
                        <Trigger Property="IsKeyboardFocused" Value="True">
                            <Setter TargetName="bd" Property="BorderBrush" Value="{StaticResource GjPinkBrush}"/>
                        </Trigger>
                        <Trigger Property="IsEnabled" Value="False">
                            <Setter Property="Foreground" Value="{StaticResource GjDimBrush}"/>
                            <Setter TargetName="bd" Property="BorderBrush" Value="{StaticResource GjLineBrush}"/>
                        </Trigger>
                    </ControlTemplate.Triggers>
                </ControlTemplate>
            </Setter.Value>
        </Setter>
    </Style>

    <Style TargetType="CheckBox">
        <Setter Property="Foreground" Value="{StaticResource GjTextBrush}"/>
        <Setter Property="Template">
            <Setter.Value>
                <ControlTemplate TargetType="CheckBox">
                    <StackPanel Orientation="Horizontal" Background="Transparent">
                        <Border x:Name="box" Width="18" Height="18" CornerRadius="5" BorderThickness="1"
                                BorderBrush="{StaticResource GjBorderBrush}" Background="{StaticResource GjDeepBrush}">
                            <Path x:Name="tick" Data="M3,9 L7,13 L15,4" Stroke="White" StrokeThickness="2" Visibility="Collapsed"/>
                        </Border>
                        <ContentPresenter Margin="8,0,0,0" VerticalAlignment="Center"/>
                    </StackPanel>
                    <ControlTemplate.Triggers>
                        <Trigger Property="IsChecked" Value="True">
                            <Setter TargetName="box" Property="Background" Value="{StaticResource GjPinkBrush}"/>
                            <Setter TargetName="box" Property="BorderBrush" Value="{StaticResource GjPinkBrush}"/>
                            <Setter TargetName="tick" Property="Visibility" Value="Visible"/>
                        </Trigger>
                        <Trigger Property="IsMouseOver" Value="True">
                            <Setter TargetName="box" Property="BorderBrush" Value="{StaticResource GjVioletBrush}"/>
                        </Trigger>
                    </ControlTemplate.Triggers>
                </ControlTemplate>
            </Setter.Value>
        </Setter>
    </Style>

    <Style TargetType="ProgressBar">
        <Setter Property="Height" Value="6"/>
        <Setter Property="Foreground" Value="{StaticResource GjNeonBrush}"/>
        <Setter Property="Background" Value="{StaticResource GjDeepBrush}"/>
        <Setter Property="BorderThickness" Value="0"/>
        <Setter Property="Template">
            <Setter.Value>
                <ControlTemplate TargetType="ProgressBar">
                    <Grid>
                        <Border x:Name="PART_Track" Background="{TemplateBinding Background}" CornerRadius="3"/>
                        <Border x:Name="PART_Indicator" Background="{TemplateBinding Foreground}" CornerRadius="3"
                                HorizontalAlignment="Left"/>
                    </Grid>
                </ControlTemplate>
            </Setter.Value>
        </Setter>
    </Style>

    <Style TargetType="ToolTip">
        <Setter Property="Foreground" Value="{StaticResource GjTextBrush}"/>
        <Setter Property="Background" Value="{StaticResource GjPanelHiBrush}"/>
        <Setter Property="BorderBrush" Value="{StaticResource GjLineBrush}"/>
        <Setter Property="Padding" Value="8,4"/>
    </Style>

    <Style TargetType="ComboBox">
        <Setter Property="Foreground" Value="{StaticResource GjTextBrush}"/>
        <Setter Property="Background" Value="{StaticResource GjDeepBrush}"/>
        <Setter Property="BorderBrush" Value="{StaticResource GjBorderBrush}"/>
    </Style>
"""


# --------------------------------------------------------------------------------------------------- VS Code
def vscode():
    a = rgba_hex
    colors = {
        "editor.background": C["bg"], "editor.foreground": C["text"],
        "editor.lineHighlightBackground": a(C["panel"], 0.8), "editor.selectionBackground": a(C["purple"], 0.45),
        "editor.inactiveSelectionBackground": a(C["purple"], 0.25), "editor.findMatchBackground": a(C["gold"], 0.35),
        "editor.findMatchHighlightBackground": a(C["gold"], 0.18), "editorCursor.foreground": C["pink"],
        "editorLineNumber.foreground": C["dim"], "editorLineNumber.activeForeground": C["muted"],
        "editorIndentGuide.background1": C["line"], "editorIndentGuide.activeBackground1": C["border"],
        "editorWhitespace.foreground": C["line"], "editorBracketMatch.background": a(C["pink"], 0.2),
        "editorBracketMatch.border": C["pinkSoft"], "editorWidget.background": C["panelHi"],
        "editorWidget.border": C["line"], "editorSuggestWidget.background": C["panelHi"],
        "editorSuggestWidget.selectedBackground": C["cardSel"], "editorHoverWidget.background": C["panelHi"],
        "editorGroupHeader.tabsBackground": C["deep"], "editorError.foreground": C["err"],
        "editorWarning.foreground": C["gold"], "editorInfo.foreground": C["violet"],
        "editorGutter.addedBackground": C["ok"], "editorGutter.modifiedBackground": C["gold"],
        "editorGutter.deletedBackground": C["err"],
        "activityBar.background": C["deep"], "activityBar.foreground": C["text"],
        "activityBar.inactiveForeground": C["dim"], "activityBarBadge.background": C["pink"],
        "activityBarBadge.foreground": C["onAccent"], "activityBar.activeBorder": C["pink"],
        "sideBar.background": C["deep"], "sideBar.foreground": C["muted"], "sideBar.border": C["line"],
        "sideBarSectionHeader.background": C["deep"], "sideBarTitle.foreground": C["muted"],
        "list.activeSelectionBackground": C["cardSel"], "list.activeSelectionForeground": C["text"],
        "list.inactiveSelectionBackground": C["panel"], "list.hoverBackground": C["panel"],
        "list.focusOutline": C["pinkSoft"], "list.highlightForeground": C["pinkSoft"],
        "tab.activeBackground": C["bg"], "tab.activeForeground": C["text"], "tab.inactiveBackground": C["deep"],
        "tab.inactiveForeground": C["dim"], "tab.activeBorderTop": C["pink"], "tab.border": C["deep"],
        "titleBar.activeBackground": C["deep"], "titleBar.activeForeground": C["text"],
        "titleBar.inactiveBackground": C["deep"], "titleBar.inactiveForeground": C["dim"],
        "statusBar.background": C["panel"], "statusBar.foreground": C["muted"], "statusBar.border": C["line"],
        "statusBar.debuggingBackground": C["pink"], "statusBar.debuggingForeground": C["onAccent"],
        "statusBarItem.remoteBackground": C["pink"], "statusBarItem.remoteForeground": C["onAccent"],
        "panel.background": C["deep"], "panel.border": C["line"], "panelTitle.activeBorder": C["pink"],
        "panelTitle.activeForeground": C["text"], "panelTitle.inactiveForeground": C["dim"],
        "terminal.background": C["deep"], "terminal.foreground": C["text"], "terminalCursor.foreground": C["pink"],
        "terminal.ansiBlack": C["deep"], "terminal.ansiRed": C["err"], "terminal.ansiGreen": C["ok"],
        "terminal.ansiYellow": C["gold"], "terminal.ansiBlue": "#4DC9FF", "terminal.ansiMagenta": C["pink"],
        "terminal.ansiCyan": "#6CE8FF", "terminal.ansiWhite": C["muted"], "terminal.ansiBrightBlack": C["dim"],
        "terminal.ansiBrightRed": "#FF7A90", "terminal.ansiBrightGreen": "#9DFFD6",
        "terminal.ansiBrightYellow": "#FFE08F", "terminal.ansiBrightBlue": "#8ADCFF",
        "terminal.ansiBrightMagenta": C["pinkSoft"], "terminal.ansiBrightCyan": "#A6F2FF",
        "terminal.ansiBrightWhite": C["text"],
        "input.background": C["deep"], "input.border": C["border"], "input.foreground": C["text"],
        "input.placeholderForeground": C["dim"], "inputOption.activeBorder": C["pink"],
        "dropdown.background": C["panelHi"], "dropdown.border": C["line"],
        "button.background": C["pink"], "button.foreground": C["onAccent"], "button.hoverBackground": C["pinkSoft"],
        "button.secondaryBackground": C["panelHi"], "button.secondaryForeground": C["text"],
        "focusBorder": C["pinkSoft"], "textLink.foreground": C["pinkSoft"], "textLink.activeForeground": C["gold"],
        "badge.background": C["pink"], "badge.foreground": C["onAccent"],
        "progressBar.background": C["pink"], "scrollbarSlider.background": a(C["border"], 0.5),
        "scrollbarSlider.hoverBackground": a(C["violet"], 0.6), "scrollbarSlider.activeBackground": C["violet"],
        "menu.background": C["panelHi"], "menu.selectionBackground": C["cardSel"], "menu.border": C["line"],
        "quickInput.background": C["panelHi"], "quickInputList.focusBackground": C["cardSel"],
        "notifications.background": C["panelHi"], "notificationCenterHeader.background": C["panel"],
        "peekView.border": C["pink"], "peekViewEditor.background": C["deep"], "peekViewResult.background": C["panel"],
        "peekViewTitle.background": C["panel"], "gitDecoration.modifiedResourceForeground": C["gold"],
        "gitDecoration.untrackedResourceForeground": C["ok"], "gitDecoration.deletedResourceForeground": C["err"],
        "gitDecoration.ignoredResourceForeground": C["dim"], "breadcrumb.foreground": C["dim"],
        "breadcrumb.focusForeground": C["text"], "widget.shadow": "#00000080", "selection.background": a(C["purple"], 0.6),
        "diffEditor.insertedTextBackground": a(C["ok"], 0.15), "diffEditor.removedTextBackground": a(C["err"], 0.15),
    }
    tok = lambda scope, color, style=None: {"scope": scope, "settings": {"foreground": color, **({"fontStyle": style} if style else {})}}
    tokens = [
        tok(["comment", "punctuation.definition.comment"], C["dim"], "italic"),
        tok(["keyword", "storage.type", "storage.modifier", "keyword.control", "keyword.operator.new"], C["pink"]),
        tok(["string", "string.quoted", "string.template"], C["gold"]),
        tok(["constant.numeric", "constant.language", "constant.character", "support.constant"], "#FF8A3D"),
        tok(["entity.name.function", "support.function", "meta.function-call"], C["violet"]),
        tok(["entity.name.type", "entity.name.class", "support.type", "support.class", "entity.other.inherited-class"], C["ok"]),
        tok(["variable", "variable.other", "meta.definition.variable"], C["text"]),
        tok(["variable.parameter"], "#FFB3E0", "italic"),
        tok(["variable.language", "variable.language.this", "variable.language.self"], C["pinkSoft"], "italic"),
        tok(["entity.name.tag"], C["pink"]),
        tok(["entity.other.attribute-name"], C["violet"], "italic"),
        tok(["punctuation", "meta.brace", "keyword.operator"], C["muted"]),
        tok(["entity.name.namespace", "entity.name.module"], "#4DC9FF"),
        tok(["markup.heading"], C["pink"], "bold"),
        tok(["markup.bold"], C["gold"], "bold"),
        tok(["markup.italic"], C["pinkSoft"], "italic"),
        tok(["markup.inline.raw", "markup.fenced_code"], C["ok"]),
        tok(["markup.underline.link"], C["pinkSoft"]),
        tok(["invalid"], C["err"]),
        tok(["support.type.property-name", "meta.object-literal.key"], "#4DC9FF"),
    ]
    theme = {"$schema": "vscode://schemas/color-theme", "name": "GlowJob", "type": "dark",
             "colors": colors, "tokenColors": tokens, "semanticHighlighting": True}
    write("vscode/themes/glowjob-color-theme.json", json.dumps(theme, indent=2) + "\n")
    pkg = {"name": "glowjob-theme", "displayName": "GlowJob Theme", "description": "Deep purple night, neon pink, gold and violet: the GlowJob theme.",
           "version": VERSION, "publisher": "vizcraftpl", "license": "Apache-2.0",
           "repository": {"type": "git", "url": "https://github.com/vizcraftpl/glowjob-theme"},
           "engines": {"vscode": "^1.70.0"}, "categories": ["Themes"],
           "contributes": {"themes": [{"label": "GlowJob", "uiTheme": "vs-dark", "path": "./themes/glowjob-color-theme.json"}]}}
    write("vscode/package.json", json.dumps(pkg, indent=2) + "\n")


# --------------------------------------------------------------------------------------------------- matplotlib
def matplotlib():
    cyc = ", ".join(f"'{c[1:]}'" for c in DATA)
    s = lambda n: C[n][1:]
    write("matplotlib/glowjob.mplstyle", f"""
# {HEADER}
# matplotlib:  plt.style.use("path/to/glowjob.mplstyle")
figure.facecolor: {s("bg")}
figure.edgecolor: {s("bg")}
savefig.facecolor: {s("bg")}
savefig.edgecolor: {s("bg")}
axes.facecolor: {s("panel")}
axes.edgecolor: {s("line")}
axes.labelcolor: {s("muted")}
axes.titlecolor: {s("text")}
axes.titleweight: semibold
axes.grid: True
axes.axisbelow: True
axes.spines.top: False
axes.spines.right: False
axes.prop_cycle: cycler('color', [{cyc}])
grid.color: {s("line")}
grid.linewidth: 0.8
xtick.color: {s("muted")}
ytick.color: {s("muted")}
text.color: {s("text")}
legend.facecolor: {s("panelHi")}
legend.edgecolor: {s("line")}
legend.labelcolor: {s("text")}
legend.framealpha: 1
patch.edgecolor: {s("panel")}
lines.linewidth: 2.2
image.cmap: magma
font.family: sans-serif
font.sans-serif: Segoe UI Variable Text, Segoe UI, DejaVu Sans, Arial, sans-serif
""")


if __name__ == "__main__":
    css()
    scss()
    tailwind()
    powerbi()
    compose()
    flutter()
    qt_write()
    wpf()
    vscode()
    matplotlib()
    if CHECK:
        print("out of date: " + ", ".join(STALE) if STALE else "all generated files match tokens.json")
        sys.exit(1 if STALE else 0)
