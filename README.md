# GlowJob theme

Deep purple night, neon pink, gold and violet: the look of the [GlowJob](https://github.com/vizcraftpl/glowjob) apps,
packaged for the web, data tools and desktop and mobile GUI frameworks.

![The theme in CSS](preview/img/css.png)

Every format is generated from one file, [`tokens.json`](tokens.json), so the colours, corner sizes and fonts match
everywhere.

| Format | File | Use it |
|---|---|---|
| CSS | [`css/glowjob.css`](css/glowjob.css) | Link it and add `class="gj"` to `<body>`. |
| SCSS | [`scss/_glowjob.scss`](scss/_glowjob.scss) | `@use "glowjob" as gj;` gives you variables plus `neon-border`, `card` and `glow` mixins. |
| Tailwind CSS v3 | [`tailwind/glowjob-preset.js`](tailwind/glowjob-preset.js) | `presets: [require('./glowjob-preset.js')]` |
| Tailwind CSS v4 | [`tailwind/glowjob.css`](tailwind/glowjob.css) | `@import "./glowjob.css";` after `@import "tailwindcss";` |
| Power BI | [`powerbi/GlowJob.json`](powerbi/GlowJob.json) | View › Themes › Browse for themes. |
| Tkinter / ttk | [`tk/glowjob_ttk/`](tk/glowjob_ttk) | `glowjob_ttk.set_theme(root)` |
| Qt Widgets | [`qt/glowjob.qss`](qt/glowjob.qss) | `app.setStyleSheet(...)`, for PySide, PyQt or C++. |
| WPF | [`wpf/GlowJob.xaml`](wpf/GlowJob.xaml) | Merge it into `App.xaml`. |
| Jetpack Compose | [`compose/GlowTheme.kt`](compose/GlowTheme.kt) | `GlowTheme { ... }` |
| Flutter | [`flutter/glowjob_theme.dart`](flutter/glowjob_theme.dart) | `MaterialApp(theme: glowJobTheme())` |
| VS Code | [`vscode/`](vscode) | A colour theme extension. |
| matplotlib | [`matplotlib/glowjob.mplstyle`](matplotlib/glowjob.mplstyle) | `plt.style.use(...)` |
| Design tokens | [`tokens.json`](tokens.json) | W3C design-tokens format, for Figma Tokens / Style Dictionary. |

## Palette

| Token | Colour | Used for |
|---|---|---|
| `bg` | `#120424` | Page and app background |
| `deep` | `#0B0218` | Wells: image areas, inputs |
| `panel` | `#1E0A36` | Cards, panels |
| `panelHi` | `#2A1248` | Buttons, tiles, menus, hover |
| `panelTop` | `#341758` | Pressed buttons, popovers |
| `cardSel` | `#3A0F4E` | Selected card |
| `cardSelHi` | `#4A1458` | Selected indicators (navigation, chips) |
| `line` | `#3A1F5C` | Dividers, card borders |
| `border` | `#5A2F86` | Input outlines |
| `pink` | `#FF2EA6` | Primary accent |
| `pinkSoft` | `#FF5EC4` | Links, accent text |
| `gold` | `#FFD15C` | Secondary accent, warnings |
| `purple` | `#8F2BFF` | Selection, start of the gradient |
| `violet` | `#B94DFF` | Tertiary accent |
| `text` | `#F6EEFF` | Body text |
| `muted` | `#B9A3D6` | Secondary text |
| `dim` | `#5E4A78` | Disabled |
| `ok` / `err` | `#6CFFC0` / `#FF5470` | Success / error |

- **Neon gradient:** `purple → pink → gold`, left to right. It's used on the primary button, the outline of a selected tile, and progress bars.
- **Chart series:** `#FF2EA6 #FFD15C #6CFFC0 #B94DFF #4DC9FF #FF8A3D #FF9EDB #8F2BFF`.
- **Corner radius:**
  - 8 px: buttons and inputs.
  - 10 px: tiles.
  - 12 px: cards.
  - 14 px: image wells.
  - Pill: the primary button.
- **Fonts:** Segoe UI Variable, with system fallbacks; Cascadia Mono for code.

## The formats

### CSS

```html
<link rel="stylesheet" href="css/glowjob.css">
<body class="gj">
  <div class="gj-card">
    <button class="gj-tile" aria-pressed="true">
      <span class="gj-tile-title">Relight</span><span class="gj-tile-sub">New light, same photo</span>
    </button>
    <input class="gj-input" placeholder="Describe a place…">
    <button class="gj-btn">Open…</button>
    <button class="gj-btn gj-btn-primary">Process</button>
  </div>
</body>
```

- **Components:**
  - Surfaces: `gj-card`, `gj-well`.
  - Buttons: `gj-btn`, `gj-btn-primary` (the neon button), `gj-btn-ghost`.
  - Fields: `gj-input` (inputs, selects, text areas).
  - Selectable tiles: `gj-tile`, selected with `.is-selected` or `aria-pressed`/`aria-selected`.
  - Small parts: `gj-chip`, `gj-table`, `gj-wordmark`, `gj-neon-text`, status colours `gj-ok`/`gj-warn`/`gj-err`.
  - Inside `.gj`, progress bars, checkboxes and sliders are styled too.
- **Variables:** every colour is a CSS variable, for example `--gj-pink` or `--gj-panel-hi`. There are also `--gj-neon`, `--gj-radius-*` and `--gj-data-1…8`.
- **Live demo:** [`preview/index.html`](preview/index.html).

### Tailwind CSS

The classes are the same in v3 and v4:
- Colours: `bg-gj-panel`, `text-gj-pink`, `border-gj-line`.
- Chart colours: `bg-gj-data-1` … `bg-gj-data-8`.
- Shape and effects: `rounded-gj-card`, `bg-gj-neon`, `shadow-gj-glow`.
- Fonts: `font-gj`.

### Power BI

Power BI Desktop: **View › Themes › Browse for themes** and pick `powerbi/GlowJob.json`. The theme sets these:
- **Page:** dark background, cards with 12 px corners.
- **Charts:** the chart series colours and the gradient used for colour scales.
- **Tables and matrices:** colours for rows, headers and totals.
- **Text:** the classes for titles, headers and labels.

### Tkinter / ttk

![Tk](preview/img/tk.png)

```python
import tkinter as tk
import glowjob_ttk                # copy tk/glowjob_ttk next to your code

glowjob_ttk.enable_dpi_awareness()  # Windows: sharp at 125-200 %
root = tk.Tk()
glowjob_ttk.set_theme(root)
```

This is the GlowJob PC app's own theme. It's based on [Sun Valley](https://github.com/rdbende/Sun-Valley-ttk-theme), recoloured, with rounded corners redrawn for the screen's scale.
- **Dependencies:** none, apart from `numpy` and `Pillow` for the rounded corners. Without them it falls back to Sun Valley's small corners.
- **Extra styles:** `Accent.TButton`, `Switch.TCheckbutton`, `Toggle.TButton`, `Card.TFrame`.
- **Colours:** `glowjob_ttk.COLORS` has the palette for your own canvases.
- **Demo:** `python tk/demo.py`.

### Qt Widgets

![Qt](preview/img/qt.png)

```python
QDir.addSearchPath("glowjob", "path/to/qt/icons")   # checkbox tick and drop-down arrow
app.setStyleSheet(Path("path/to/qt/glowjob.qss").read_text(encoding="utf-8"))
button.setProperty("primary", True)                  # the neon button
```

It works with PySide6, PyQt and C++ Qt. To see it, run `python qt/demo.py` (needs PySide6).

### WPF

![WPF](preview/img/wpf.png)

Add it to `App.xaml`:

```xml
<Application.Resources>
  <ResourceDictionary>
    <ResourceDictionary.MergedDictionaries>
      <ResourceDictionary Source="GlowJob.xaml"/>
    </ResourceDictionary.MergedDictionaries>
  </ResourceDictionary>
</Application.Resources>
```

- **Styled by default:** `Button`, `TextBox`, `CheckBox`, `ProgressBar`, `ToolTip` and `ComboBox` (colours only).
- **Named styles:** `GjPrimaryButton`, `GjCard` (a `Border`), `GjTile` (a `ToggleButton`), `GjMuted` (a `TextBlock`).
- **Brushes:** `GjPinkBrush`, `GjNeonBrush` and the rest of the palette.
- **Demo without building:** `powershell -STA -File wpf\Demo.ps1`.

### Jetpack Compose

Copy `compose/GlowTheme.kt` into your app and change its `package` line. It gives you:
- **`GlowTheme { }`:** a Material 3 colour scheme and shapes.
- **`Glow.*`:** the colours, the `Glow.Neon` brush and the corner sizes.
- **Components:** `NeonButton`, `GlowTile` and `Wordmark`.

### Flutter

```dart
import 'glowjob_theme.dart';
MaterialApp(theme: glowJobTheme(), home: ...);
```

- **Theme:** `glowJobTheme()` returns a Material 3 `ThemeData` that covers cards, buttons, inputs, sliders, progress bars, chips and tooltips.
- **Colours:** `GlowColors` and the `GlowColors.neon` gradient.
- **Widget:** `NeonButton`.
- **Version:** needs Flutter 3.27 or later.

### VS Code

Run `npx @vscode/vsce package` in `vscode/`, then install the `.vsix` it makes. Colours in code:
- Keywords pink.
- Strings gold.
- Functions violet.
- Types mint.
- Numbers orange.
- Comments dim purple.

### matplotlib

![matplotlib](preview/img/mpl.png)

```python
plt.style.use("path/to/matplotlib/glowjob.mplstyle")
```

## Changing the theme

1. Edit `tokens.json`.
2. Run `python build.py`. It uses only the standard library.
3. Run `python build.py --check` to confirm the generated files match the tokens. CI can use it too.

The Tk theme in `tk/` is the exception: its colours are baked into a sprite sheet, recoloured from Sun Valley by `tk/make_tk_theme.py` (needs `sv-ttk`, `numpy` and `pillow`). It is also the GlowJob PC app's theme, used from this repository.

## How it was checked

| Format | Check |
|---|---|
| CSS | Rendered in Edge: [`preview/index.html`](preview/index.html), screenshot above. |
| Tailwind v3 (3.4.17) | Built with the preset; generated classes inspected. |
| Tailwind v4 (4.1.11) | Built with the CSS; generated classes inspected. |
| Power BI | Validated against Microsoft's report theme schema 2.159, every property name included. Not yet opened in Power BI Desktop. |
| Tk | Rendered (screenshot above). |
| Qt | Rendered with PySide6 6.12 (screenshot above). |
| WPF | Loaded and rendered by .NET Framework WPF (screenshot above). |
| Compose | Compiled with Kotlin in an Android project (Compose BOM 2026.11). |
| VS Code | Packaged with vsce. |
| matplotlib | Rendered with matplotlib 3.11 (screenshot above). |
| Flutter | Not compiled: no Flutter SDK was available. |

## Licence

Copyright 2026 Vizcraft.pl Jacek Jabłonowski, licensed under the [Apache License 2.0](LICENSE).

The Tk theme in `tk/glowjob_ttk/tcl` is a modified version of the Sun Valley ttk theme by rdbende. Sun Valley is under the MIT licence; see [NOTICE](NOTICE).
