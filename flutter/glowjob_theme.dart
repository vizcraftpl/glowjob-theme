// GlowJob Theme - generated from tokens.json by build.py, do not edit by hand. Copyright 2026 Vizcraft.pl Jacek Jabłonowski. SPDX-License-Identifier: Apache-2.0
// Flutter (Material 3):  MaterialApp(theme: glowJobTheme(), ...)
import 'package:flutter/material.dart';

/// GlowJob palette: deep purple night, neon pink, gold and violet.
class GlowColors {
  GlowColors._();
  static const bg = Color(0xFF120424);
  static const deep = Color(0xFF0B0218);
  static const panel = Color(0xFF1E0A36);
  static const panelHi = Color(0xFF2A1248);
  static const panelTop = Color(0xFF341758);
  static const cardSel = Color(0xFF3A0F4E);
  static const cardSelHi = Color(0xFF4A1458);
  static const line = Color(0xFF3A1F5C);
  static const border = Color(0xFF5A2F86);
  static const pink = Color(0xFFFF2EA6);
  static const pinkSoft = Color(0xFFFF5EC4);
  static const gold = Color(0xFFFFD15C);
  static const purple = Color(0xFF8F2BFF);
  static const violet = Color(0xFFB94DFF);
  static const text = Color(0xFFF6EEFF);
  static const muted = Color(0xFFB9A3D6);
  static const dim = Color(0xFF5E4A78);
  static const ok = Color(0xFF6CFFC0);
  static const warn = Color(0xFFFFD15C);
  static const err = Color(0xFFFF5470);
  static const onAccent = Color(0xFFFFFFFF);

  /// Chart series colours, in order.
  static const data = <Color>[Color(0xFFFF2EA6), Color(0xFFFFD15C), Color(0xFF6CFFC0), Color(0xFFB94DFF), Color(0xFF4DC9FF), Color(0xFFFF8A3D), Color(0xFFFF9EDB), Color(0xFF8F2BFF)];

  /// The logo's neon sweep: purple -> pink -> gold.
  static const neon = LinearGradient(colors: [purple, pink, gold]);

  static const controlRadius = 8.0;
  static const tileRadius = 10.0;
  static const cardRadius = 12.0;
  static const largeRadius = 14.0;
}

ThemeData glowJobTheme() {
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
}

/// Primary action: neon gradient pill with a pink glow.
class NeonButton extends StatelessWidget {
  const NeonButton({super.key, required this.label, this.onPressed});
  final String label;
  final VoidCallback? onPressed;

  @override
  Widget build(BuildContext context) {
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
  }
}
