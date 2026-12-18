package org.goldenphysics.gppwiki.ui

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

/**
 * House style: encyclopedia register, professional and quiet.
 * Gold (#D99A16) is used for accent lines only — dividers, rules under
 * headings, card borders — never as a fill or body-text colour. (On the
 * light background gold is a rule colour, not a text colour; every
 * meaning it carries is also carried by text.)
 *
 * Typography: serif for article prose and headings, sans for labels and
 * navigation, monospace for Lean names and statements. Body text is
 * 17sp/26sp; secondary text uses onSurfaceVariant, which holds at least
 * 7.5:1 contrast on both backgrounds.
 */
val GoldLine = Color(0xFFD99A16)

private val LightColors = lightColorScheme(
    primary = Color(0xFF23272F),
    onPrimary = Color(0xFFFFFFFF),
    background = Color(0xFFF7F7F4),
    onBackground = Color(0xFF16181D),
    surface = Color(0xFFFFFFFF),
    onSurface = Color(0xFF16181D),
    surfaceVariant = Color(0xFFECEEEA),
    onSurfaceVariant = Color(0xFF4A4F57),
    outline = Color(0xFFC9CCC6),
    outlineVariant = Color(0xFFDDDFDA)
)

private val DarkColors = darkColorScheme(
    primary = Color(0xFFE8EAED),
    onPrimary = Color(0xFF101418),
    background = Color(0xFF0E1116),
    onBackground = Color(0xFFE8EAED),
    surface = Color(0xFF161B22),
    onSurface = Color(0xFFE8EAED),
    surfaceVariant = Color(0xFF1E242E),
    onSurfaceVariant = Color(0xFFA7ADB8),
    outline = Color(0xFF39414E),
    outlineVariant = Color(0xFF262D38)
)

private val WikiTypography = Typography(
    headlineMedium = TextStyle(
        fontFamily = FontFamily.Serif,
        fontWeight = FontWeight.SemiBold,
        fontSize = 28.sp,
        lineHeight = 34.sp,
        letterSpacing = (-0.2).sp
    ),
    titleLarge = TextStyle(
        fontFamily = FontFamily.Serif,
        fontWeight = FontWeight.SemiBold,
        fontSize = 21.sp,
        lineHeight = 27.sp
    ),
    titleMedium = TextStyle(
        fontWeight = FontWeight.SemiBold,
        fontSize = 16.sp,
        lineHeight = 22.sp
    ),
    bodyLarge = TextStyle(
        fontFamily = FontFamily.Serif,
        fontSize = 17.sp,
        lineHeight = 26.sp
    ),
    bodyMedium = TextStyle(fontSize = 14.sp, lineHeight = 20.sp),
    labelMedium = TextStyle(
        fontWeight = FontWeight.Medium,
        fontSize = 12.sp,
        lineHeight = 16.sp,
        letterSpacing = 0.4.sp
    )
)

@Composable
fun GPPWikiTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    content: @Composable () -> Unit
) {
    MaterialTheme(
        colorScheme = if (darkTheme) DarkColors else LightColors,
        typography = WikiTypography,
        content = content
    )
}
