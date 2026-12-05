// GlowJob Theme - generated from tokens.json by build.py, do not edit by hand. Copyright 2026 Vizcraft.pl Jacek Jabłonowski. SPDX-License-Identifier: Apache-2.0
// Jetpack Compose (Material 3). Copy into your app, change the package, wrap your UI in GlowTheme { }.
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
object Glow {
    val Bg = Color(0xFF120424)
    val Deep = Color(0xFF0B0218)
    val Panel = Color(0xFF1E0A36)
    val PanelHi = Color(0xFF2A1248)
    val PanelTop = Color(0xFF341758)
    val CardSel = Color(0xFF3A0F4E)
    val CardSelHi = Color(0xFF4A1458)
    val Line = Color(0xFF3A1F5C)
    val Border = Color(0xFF5A2F86)
    val Pink = Color(0xFFFF2EA6)
    val PinkSoft = Color(0xFFFF5EC4)
    val Gold = Color(0xFFFFD15C)
    val Purple = Color(0xFF8F2BFF)
    val Violet = Color(0xFFB94DFF)
    val Text = Color(0xFFF6EEFF)
    val Muted = Color(0xFFB9A3D6)
    val Dim = Color(0xFF5E4A78)
    val Ok = Color(0xFF6CFFC0)
    val Warn = Color(0xFFFFD15C)
    val Err = Color(0xFFFF5470)
    val OnAccent = Color(0xFFFFFFFF)

    /** Chart series colours, in order. */
    val Data = listOf(Color(0xFFFF2EA6), Color(0xFFFFD15C), Color(0xFF6CFFC0), Color(0xFFB94DFF), Color(0xFF4DC9FF), Color(0xFFFF8A3D), Color(0xFFFF9EDB), Color(0xFF8F2BFF))

    /** The logo's neon sweep: purple -> pink -> gold. */
    val Neon = Brush.horizontalGradient(listOf(Purple, Pink, Gold))

    val ControlRadius: Dp = 8.dp
    val TileRadius: Dp = 10.dp
    val CardRadius: Dp = 12.dp
    val LargeRadius: Dp = 14.dp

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
}

@Composable
fun GlowTheme(content: @Composable () -> Unit) =
    MaterialTheme(colorScheme = Glow.scheme, shapes = Glow.shapes, content = content)

/** Primary action: neon gradient pill with a pink glow. */
@Composable
fun NeonButton(text: String, enabled: Boolean = true, modifier: Modifier = Modifier, onClick: () -> Unit) {
    val shape = RoundedCornerShape(50)
    Box(modifier
        .alpha(if (enabled) 1f else 0.35f)
        .shadow(if (enabled) 14.dp else 0.dp, shape, ambientColor = Glow.Pink, spotColor = Glow.Pink)
        .clip(shape).background(Glow.Neon)
        .clickable(enabled = enabled, onClick = onClick)
        .padding(horizontal = 22.dp, vertical = 10.dp), contentAlignment = Alignment.Center) {
        Text(text, color = Glow.OnAccent, fontWeight = FontWeight.Bold, fontSize = 15.sp,
            style = MaterialTheme.typography.labelLarge.copy(shadow = Shadow(Color(0x66000000), blurRadius = 6f)))
    }
}

/** The wordmark: "Glow" gold + "Job" pink, each with a soft neon halo. */
@Composable
fun Wordmark(modifier: Modifier = Modifier, fontSize: TextUnit = 21.sp) {
    Text(buildAnnotatedString {
        pushStyle(SpanStyle(color = Glow.Gold, shadow = Shadow(Glow.Gold.copy(alpha = 0.7f), blurRadius = 18f)))
        append("Glow"); pop()
        pushStyle(SpanStyle(color = Glow.PinkSoft, shadow = Shadow(Glow.Pink.copy(alpha = 0.8f), blurRadius = 18f)))
        append("Job"); pop()
    }, fontSize = fontSize, fontWeight = FontWeight.Bold, modifier = modifier)
}

/** Selectable card (mode / option): deeper fill and neon outline when selected. */
@Composable
fun GlowTile(title: String, subtitle: String, selected: Boolean, modifier: Modifier = Modifier, onClick: () -> Unit) {
    val shape = RoundedCornerShape(Glow.TileRadius)
    androidx.compose.foundation.layout.Column(modifier
        .clip(shape)
        .background(if (selected) Glow.CardSel else Glow.PanelHi)
        .then(if (selected) Modifier.border(1.5.dp, Glow.Neon, shape) else Modifier)
        .clickable(onClick = onClick)
        .padding(horizontal = 10.dp, vertical = 6.dp)) {
        Text(title, color = Glow.Text, fontSize = 13.sp, fontWeight = FontWeight.SemiBold, maxLines = 1)
        Text(subtitle, color = if (selected) Glow.PinkSoft else Glow.Muted, fontSize = 11.sp, maxLines = 2)
    }
}
