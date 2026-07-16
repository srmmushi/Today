"""CLI argument definitions — 700+ auto-generated parameters."""

from typing import Dict, List, Any, Set


def _expand_alias(*names):
    """Return list of names, expanding aliases."""
    return list(names)


CATEGORY = {
    "display", "weather", "fortune", "calendar", "ascii",
    "output", "network", "config", "plugin", "debug",
}

BOOL_ACTIONS = ["store_true", "store_false", "store_const"]


class ArgumentDefinitions:
    def __init__(self):
        self.arguments: List[Dict[str, Any]] = []
        self._seen: Set[str] = set()
        self._build_definitions()

    def _add(self, name: str, *args, **kwargs) -> None:
        if name in self._seen:
            return
        self._seen.add(name)
        arg = {"name": name}
        for a in args:
            if isinstance(a, str) and a.startswith("-") and a not in self._seen:
                self._seen.add(a)
                arg["short"] = a
            elif a in ("store_true", "store_false", "store_const"):
                arg["action"] = a
            elif isinstance(a, type):
                arg["type"] = a
            else:
                arg.setdefault("default", a)
        for k, v in kwargs.items():
            arg[k] = v
        if "help" not in arg and name.startswith("--"):
            arg["help"] = name.lstrip("-").replace("-", " ").title()
        self.arguments.append(arg)

    def _batch(self, base, variants, type=str, default=None, help_fmt=None, action=None):
        """Generate multiple arguments from a base + variant list."""
        for v in variants:
            name = f"--{base}-{v}"
            if help_fmt:
                help_text = help_fmt.format(v=v)
            else:
                help_text = f"{base} {v}"
            if action:
                self._add(name, action, help=help_text)
            else:
                self._add(name, type, default, help=help_text)

    def _build_definitions(self) -> None:
        # ── 1. Config & Meta ──
        self._add("--config", "-C", str, None, "Config file path")
        self._add("--verbose", "-v", "store_true", False, "Verbose output")
        self._add("--debug", "store_true", False, "Debug mode")
        self._add("--quiet", "-q", "store_true", False, "Suppress output")
        self._add("--version", "store_true", False, "Show version")
        self._add("--help-all", "store_true", False, "Extended help")
        self._add("--output", str, "console", "Output mode: console, json, silent, pipe")
        self._add("--offline", "store_true", False, "Offline mode — no network")
        self._add("--no-cache", "store_true", False, "Disable cache")
        self._add("--cache-ttl", int, 1800, "Cache TTL (seconds)")

        # ── 2. Display / Appearance ──
        self._add("--theme", str, "auto", "Color theme: auto, dark, light, high-contrast")
        self._add("--border-style", str, "none", "Border: none, single, double, heavy, rounded, dotted, dashed, ascii")
        self._add("--border-color", str, None, "Border color")
        self._add("--border-width", int, 1, "Border width (1-5)")
        self._add("--border-char", str, None, "Custom border character")
        self._add("--align", str, "left", "Align: left, center, right, justify")
        self._add("--width", int, 0, "Output width (0 = auto)")
        self._add("--height", int, 0, "Output height (0 = auto)")
        self._add("--padding", int, 0, "Section padding")
        self._add("--margin", int, 0, "Section margin")
        self._add("--spacing", int, 1, "Section spacing")
        self._add("--no-color", "store_true", False, "Disable color output")
        self._add("--no-emoji", "store_true", None, "Disable emoji")
        self._add("--no-icons", "store_true", None, "Disable icon display")
        self._add("--emoji-style", str, "default", "Emoji style: default, simple, detailed, minimal, colorful, monochrome")
        self._add("--icon-style", str, None, "Alias for --emoji-style")
        self._add("--icon-set", str, "default", "Icon set: default, weather, nature, simple")
        self._add("--icon-size", str, "normal", "Icon size: small, normal, large")
        self._add("--icon-color", str, None, "Icon color override")
        self._add("--show-icons", "store_true", None, "Force show icons")
        self._add("--hide-icons", "store_true", None, "Force hide icons")
        self._add("--color-scheme", str, "default", "Color scheme: default, nord, dracula, solarized, monokai, gruvbox, catppuccin, tokyo-night")
        self._add("--color-mode", str, "auto", "Color mode: auto, 16, 256, truecolor, mono")
        self._add("--color-depth", str, "auto", "Color depth: auto, 4bit, 8bit, 24bit")
        self._add("--color-palette", str, None, "Custom color palette")
        self._add("--auto-width", "store_true", False, "Auto-detect terminal width")

        # ── 3. Language / Locale ──
        self._add("--language", "-l", str, "en", "Language: en, zh, ja, ko, de, fr, es, pt, ru, ar")
        self._add("--locale", str, None, "Locale override")
        self._add("--timezone", "-tz", str, "auto", "Timezone (auto or IANA name)")
        self._add("--time-format", str, "24h", "Time format: 12h, 24h, iso, relative")
        self._add("--time-style", str, "normal", "Time style: normal, short, full, relative")
        self._add("--date-format", str, "iso", "Date format: iso, us, eu, jp, cn, relative")
        self._add("--date-style", str, "normal", "Date style: normal, short, full, ordinal")
        self._add("--weekday-style", str, "short", "Weekday: short, long, min")
        self._add("--month-style", str, "short", "Month: short, long, numeric")
        self._add("--number-format", str, "western", "Number: western, arabic, chinese, roman")
        self._add("--numeric-system", str, "western", "Numeric system")
        self._add("--calendar-locale", str, None, "Calendar locale override")
        self._add("--translation-file", str, None, "Custom translation file path")
        self._add("--encoding", str, "utf-8", "Output encoding")

        # ── 4. Section Order / Visibility ──
        self._add("--order", str, None, "Section order: ascii,calendar,fortune,weather")
        self._add("--ascii-only", "store_true", None, "ASCII art only")
        self._add("--calendar-only", "store_true", None, "Calendar only")
        self._add("--fortune-only", "store_true", None, "Fortune only")
        self._add("--weather-only", "store_true", None, "Weather only")
        self._add("--time-only", "store_true", None, "Time only")
        self._add("--no-ascii", "store_true", None, "Hide ASCII art")
        self._add("--no-calendar", "store_true", None, "Hide calendar")
        self._add("--no-fortune", "store_true", None, "Hide fortune")
        self._add("--no-weather", "store_true", None, "Hide weather")
        self._add("--no-time", "store_true", None, "Hide time display")
        self._add("--no-header", "store_true", None, "Hide section headers")
        self._add("--no-footer", "store_true", None, "Hide footer")
        self._add("--no-separator", "store_true", None, "Hide section separators")
        self._add("--no-title", "store_true", None, "Hide title")
        self._add("--section-spacing", int, None, "Spacing between sections")
        self._add("--compact", "store_true", None, "Compact mode — minimal spacing")

        # ── 5. ASCII Art (200+ params) ──
        self._add("--font", "-f", str, None, "ASCII font")
        self._add("--ascii-font", str, None, "ASCII font (alias)")
        self._add("--ascii-text", str, "Today", "Custom ASCII text content")
        self._add("--title-text", str, None, "Title text")
        self._add("--subtitle-text", str, None, "Subtitle text")
        self._add("--header-text", str, None, "Header text")
        self._add("--footer-text", str, None, "Footer text")
        self._add("--caption-text", str, None, "Caption text")
        self._add("--label-text", str, None, "Section label text")
        self._add("--list-fonts", "store_true", False, "List available fonts")

        # ASCII: font properties
        self._batch("font", ["family", "weight", "width", "height", "size", "stretch", "style", "variant", "smooth", "outline", "inline", "hollow", "shadow", "3d", "slant", "baseline", "leading", "tracking", "kerning", "spacing", "scale", "density", "contrast", "brightness"], type=str, help_fmt="Font {v}")
        self._add("--font-bold", "store_true", None, "Bold font")
        self._add("--font-italic", "store_true", None, "Italic font")
        self._add("--font-underline", "store_true", None, "Underline font")
        self._add("--font-strikethrough", "store_true", None, "Strikethrough font")
        self._add("--font-blink", "store_true", None, "Blinking font")
        self._add("--font-color", str, None, "Font color")
        self._add("--font-bg", str, None, "Font background color")

        # ASCII: gradient
        self._batch("gradient", ["theme", "mode", "direction", "style", "palette", "scheme", "profile", "type", "map", "curve", "function", "blend", "dither", "smooth", "repeat", "mirror", "stretch", "offset", "speed", "fps", "steps", "layers", "angle", "origin", "start", "end", "from", "to", "color1", "color2", "color3", "color4", "color5", "midpoint", "softness", "intensity", "opacity", "saturation", "brightness", "contrast"], type=str, help_fmt="Gradient {v}")
        self._add("--no-gradient", "store_true", None, "Disable gradient")
        self._add("--gradient-disable", "store_true", None, "Disable gradient")
        self._add("--gradient-enable", "store_true", None, "Enable gradient")

        # ASCII: render
        self._batch("render", ["method", "engine", "backend", "driver", "quality", "speed", "threads", "workers", "buffer", "cache", "target", "mode", "format", "path", "output", "dpi", "scale", "filter", "kernel", "antialias", "threshold", "tolerance", "precision", "iterations", "passes"], type=str, help_fmt="Render {v}")

        # ASCII: chars
        self._batch("char", ["set", "map", "table", "density", "range", "min", "max", "black", "white", "fill", "empty", "shade", "dot", "block", "half", "quarter", "solid", "outline", "custom", "override", "invert", "reverse", "bright", "dim"], type=str, help_fmt="Character {v}")

        # ASCII: effects
        self._add("--ascii-effect", str, None, "ASCII effect: none, shadow, glow, outline, neon, retro, matrix, rain, fire, smoke, wave, pulse, breathe, sparkle, glitch, static, scanline, vignette")
        self._add("--ascii-shadow", "store_true", None, "ASCII shadow effect")
        self._add("--ascii-glow", "store_true", None, "ASCII glow effect")
        self._add("--ascii-outline", "store_true", None, "ASCII outline effect")
        self._add("--ascii-neon", "store_true", None, "ASCII neon effect")
        self._add("--ascii-retro", "store_true", None, "ASCII retro effect")
        self._add("--ascii-matrix", "store_true", None, "ASCII matrix effect")
        self._add("--ascii-glitch", "store_true", None, "ASCII glitch effect")
        self._add("--ascii-wave", "store_true", None, "ASCII wave effect")
        self._add("--ascii-pulse", "store_true", None, "ASCII pulse effect")
        self._add("--ascii-sparkle", "store_true", None, "ASCII sparkle effect")
        self._add("--ascii-scanline", "store_true", None, "ASCII scanline effect")
        self._add("--ascii-vignette", "store_true", None, "ASCII vignette effect")
        self._add("--ascii-flip", "store_true", None, "Flip ASCII art")
        self._add("--ascii-mirror", "store_true", None, "Mirror ASCII art")
        self._add("--ascii-flip-x", "store_true", None, "Flip horizontal")
        self._add("--ascii-flip-y", "store_true", None, "Flip vertical")
        self._add("--ascii-rotate", float, 0, "Rotate ASCII art (degrees)")
        self._add("--ascii-scale", float, 1.0, "Scale ASCII art (factor)")

        # ASCII: color options
        self._batch("ascii", ["color", "bg", "fg", "dim", "bright", "bold", "italic", "underline", "strike", "blink", "reverse", "conceal", "overline", "underline-style", "overline-style"], type=str, help_fmt="ASCII {v}")
        self._add("--no-ascii-color", "store_true", None, "Disable ASCII color")
        self._add("--ascii-color-mode", str, None, "ASCII color mode")
        self._add("--ascii-gradient", str, None, "ASCII gradient colors")
        self._add("--ascii-palette", str, None, "ASCII color palette")

        # ASCII: layout
        self._batch("ascii", ["width", "height", "x", "y", "offset-x", "offset-y", "padding", "margin", "align", "valign", "wrap", "clip", "overflow", "shrink", "expand", "crop", "trim", "pad"], type=str, help_fmt="ASCII layout {v}")

        # ASCII: border
        self._batch("ascii", ["border", "border-style", "border-color", "border-width", "border-char", "border-top", "border-bottom", "border-left", "border-right", "border-corner", "border-radius", "border-collapse"], type=str, help_fmt="ASCII border {v}")

        # ASCII: meta
        self._batch("ascii", ["variant", "version", "level", "layer", "priority", "weight", "rank", "index", "id", "name", "label", "tag", "group", "category", "type"], type=str, help_fmt="ASCII {v}")

        # ── 6. Weather (120+ params) ──
        self._add("--city", str, None, "Weather city")
        self._add("--region", str, None, "Region")
        self._add("--country", str, None, "Country code")
        self._add("--weather-source", str, "auto", "Weather source: auto, uapis, open-meteo, wttr, openweather, weather-api, visual-crossing, accuweather, tomorrow, climacell")
        self._add("--weather-api-key", str, None, "Weather API key")
        self._add("--forecast-days", int, 1, "Forecast days (0-7)")
        self._add("--forecast-hours", int, 0, "Forecast hours (0-48)")
        self._add("--forecast-interval", int, 1, "Forecast interval (hours)")
        self._add("--forecast-format", str, "table", "Forecast format: table, list, json, chart, sparkline, bar, line")
        self._add("--forecast-chart-width", int, 40, "Forecast chart width")
        self._add("--forecast-chart-style", str, "bar", "Forecast chart style: bar, line, area, spark")

        # Weather: units
        self._add("--unit", str, "celsius", "Temperature unit: celsius, fahrenheit, kelvin")
        self._add("--wind-unit", str, "kmh", "Wind unit: kmh, mph, ms, knots, beaufort")
        self._add("--pressure-unit", str, "hpa", "Pressure unit: hpa, mbar, inhg, mmhg, psi, atm")
        self._add("--visibility-unit", str, "km", "Visibility unit: km, miles, meters")
        self._add("--precip-unit", str, "mm", "Precipitation unit: mm, inch")
        self._add("--speed-unit", str, None, "Speed unit (alias)")
        self._add("--temp-format", str, None, "Temperature display format")
        self._add("--temp-precision", int, 1, "Temperature decimals")

        # Weather: display toggles
        toggles = ["show-", "hide-"]
        fields = ["temp", "temperature", "humidity", "wind", "pressure", "visibility",
                    "uv", "uv-index", "cloud", "cloud-cover", "rain", "snow", "precip",
                    "precipitation", "feels-like", "dew-point", "heat-index",
                    "wind-chill", "sunrise", "sunset", "moon", "moon-phase",
                    "condition", "icon", "description", "detail", "extra",
                    "aqi", "air-quality", "alert", "warning", "advisory",
                    "alerts", "warnings", "advisories",
                    "location", "city-name", "region-name", "country-name",
                    "time", "timestamp", "update-time", "fetch-time",
                    "source", "credit", "attribution", "powered-by",
                    "header", "title", "label", "separator", "divider",
                    "min", "max", "high", "low", "average", "median",
                    "morning", "afternoon", "evening", "night",
                    "today", "tomorrow", "yesterday",
                    "hourly", "daily", "weekly",
                    "map", "radar", "satellite",
                    "summary", "overview", "extended",
                    "icon-native", "icon-emoji", "icon-ascii"]
        for t in toggles:
            for f in fields:
                self._add(f"--{t}{f}", "store_true", None, f"{t}{f}")

        # Weather: AQI
        self._batch("aqi", ["enable", "style", "format", "detail", "threshold", "color", "icon", "label", "scale", "standard", "source", "endpoint", "key", "token", "pollutant", "pm25", "pm10", "o3", "no2", "so2", "co"], type=str, help_fmt="AQI {v}")
        self._add("--no-aqi", "store_true", None, "Hide AQI")

        # Weather: alerts
        self._batch("alert", ["enable", "style", "level", "severity", "color", "format", "sound", "vibrate", "popup", "notify", "threshold", "max-count", "min-severity", "region", "source"], type=str, help_fmt="Alert {v}")
        self._add("--no-alert", "store_true", None, "Hide weather alerts")

        # Weather: fetch
        self._batch("fetch", ["timeout", "retry", "delay", "backoff", "max-retries", "interval", "cooldown", "throttle", "concurrent", "batch", "parallel"], type=int, help_fmt="Fetch {v} (seconds)")
        self._add("--fetch-user-agent", str, None, "Custom user agent")

        # Weather: extra
        self._batch("weather", ["layout", "template", "format", "width", "height", "compact", "detailed", "minimal", "full", "extended", "color", "theme", "style", "variant", "mode", "order", "sort", "filter", "group", "section", "subsection"], type=str, help_fmt="Weather {v}")

        # ── 7. Calendar (80+ params) ──
        self._add("--year", int, None, "Calendar year")
        self._add("--month", int, None, "Calendar month (1-12)")
        self._add("--day", int, None, "Calendar day")
        self._add("--week-start", str, "monday", "Week start: monday, sunday, saturday")
        self._add("--calendar-style", str, "default", "Calendar style")

        # Calendar: display
        self._batch("calendar", ["layout", "template", "format", "variant", "mode", "border", "border-style", "border-color", "border-width", "padding", "spacing", "width", "height", "compact", "minimal", "detailed", "full", "extended", "color", "theme", "style", "align", "valign"], type=str, help_fmt="Calendar {v}")

        # Calendar: cells
        self._batch("cell", ["width", "height", "padding", "spacing", "margin", "gap", "border", "border-style", "border-color", "radius", "color", "bg", "style", "format", "align", "valign", "truncate", "wrap"], type=str, help_fmt="Calendar cell {v}")

        # Calendar: day
        self._batch("day", ["color", "bg", "style", "format", "prefix", "suffix", "width", "align", "pad", "font", "weight", "decorate", "case", "transform"], type=str, help_fmt="Day {v}")

        # Calendar: highlight
        self._batch("highlight", ["today", "weekend", "holiday", "event", "special", "sunday", "saturday", "weekday", "first-day", "last-day", "selected", "range", "active", "focus", "current", "past", "future", "adjacent", "other-month", "empty", "disabled", "weekend-color", "holiday-color", "today-color", "event-color", "special-color", "weekend-bg", "holiday-bg", "today-bg", "event-bg", "weekend-style", "holiday-style", "today-style", "event-style", "weekend-format", "holiday-format", "today-format", "event-format"], type=str, help_fmt="Highlight {v}")
        self._add("--no-highlight", "store_true", None, "Disable highlighting")

        # Calendar: week
        self._batch("week", ["number", "number-style", "number-color", "number-bg", "number-format", "number-align", "number-width", "header", "header-style", "header-color", "header-bg", "header-format", "header-align", "separator", "separator-style", "separator-color"], type=str, help_fmt="Week {v}")

        # Calendar: lunar
        self._add("--no-lunar", "store_true", None, "Hide lunar date")
        self._add("--show-lunar", "store_true", None, "Show lunar date")
        self._add("--lunar-format", str, "full", "Lunar format: full, short, minimal")
        self._add("--lunar-color", str, None, "Lunar date color")
        self._add("--lunar-style", str, None, "Lunar date style")
        self._add("--lunar-align", str, None, "Lunar date alignment")
        self._add("--lunar-position", str, "below", "Lunar position: below, inline, right")
        self._add("--lunar-detail", str, "normal", "Lunar detail: normal, full, festival-only")
        self._add("--lunar-solar-term", "store_true", None, "Show solar terms")
        self._add("--lunar-festival", "store_true", None, "Show lunar festivals")
        self._add("--lunar-ganzhi", "store_true", None, "Show Ganzhi (stem-branch)")
        self._add("--lunar-animal", "store_true", None, "Show zodiac animal")
        self._add("--lunar-element", "store_true", None, "Show five elements")

        # Calendar: time
        self._add("--time-enabled", "store_true", None, "Enable time display")
        self._add("--no-time-enabled", "store_true", None, "Disable time display")
        self._add("--time-style", str, None, "Time display style")
        self._add("--time-color", str, None, "Time display color")
        self._add("--time-format", str, None, "Time display format")
        self._add("--time-align", str, None, "Time display alignment")
        self._add("--time-label", str, None, "Time label text")
        self._add("--show-seconds", "store_true", None, "Show seconds in time")
        self._add("--hide-seconds", "store_true", None, "Hide seconds in time")
        self._add("--show-ampm", "store_true", None, "Show AM/PM")
        self._add("--hide-ampm", "store_true", None, "Hide AM/PM")
        self._add("--timezone-label", "store_true", None, "Show timezone label")
        self._add("--no-timezone-label", "store_true", None, "Hide timezone label")

        # ── 8. Fortune (60+ params) ──
        self._add("--algorithm", str, "classical", "Fortune algorithm: classical, modern, hybrid, tarot, iching, astrology, numerology, bazi, ziwei")
        self._add("--fortune-detail", str, "normal", "Fortune detail: brief, normal, full, comprehensive")
        self._add("--zodiac-type", str, "both", "Zodiac: both, western, chinese")
        self._add("--zodiac-style", str, None, "Zodiac display style")
        self._add("--zodiac-color", str, None, "Zodiac color")
        self._add("--zodiac-format", str, None, "Zodiac format")
        self._add("--zodiac-symbol", "store_true", None, "Show zodiac symbols")
        self._add("--no-zodiac-symbol", "store_true", None, "Hide zodiac symbols")
        self._add("--show-advice", "store_true", None, "Show advice")
        self._add("--hide-advice", "store_true", None, "Hide advice")
        self._add("--advice-style", str, None, "Advice style")
        self._add("--advice-color", str, None, "Advice color")
        self._add("--advice-count", int, 3, "Number of advice items")
        self._add("--advice-source", str, "auto", "Advice source: auto, classical, modern, wisdom, quotes, affirmations, custom")
        self._add("--show-affirmation", "store_true", None, "Show daily affirmation")
        self._add("--hide-affirmation", "store_true", None, "Hide daily affirmation")
        self._add("--affirmation-style", str, None, "Affirmation style")
        self._add("--affirmation-color", str, None, "Affirmation color")
        self._add("--affirmation-count", int, 1, "Number of affirmations")
        self._add("--affirmation-set", str, "general", "Affirmation set: general, success, health, love, wealth, wisdom, peace, strength, growth, gratitude, mindfulness, courage, creativity, happiness, balance, purpose, abundance, joy, hope, faith, inspiration, motivation, positivity, confidence, energy, calm, clarity, focus, harmony, resilience")
        self._add("--show-lucky", "store_true", None, "Show lucky numbers")
        self._add("--lucky-number", "store_true", None, "Show lucky number")
        self._add("--lucky-color", "store_true", None, "Show lucky color")
        self._add("--lucky-direction", "store_true", None, "Show lucky direction")
        self._add("--lucky-element", "store_true", None, "Show lucky element")
        self._add("--lucky-style", str, None, "Lucky info style")
        self._add("--lucky-format", str, None, "Lucky info format")
        self._add("--hide-lucky", "store_true", None, "Hide lucky info")
        self._add("--fortune-color", str, None, "Fortune text color")
        self._add("--fortune-theme", str, None, "Fortune theme")
        self._add("--fortune-style", str, None, "Fortune display style")
        self._add("--fortune-format", str, None, "Fortune format")
        self._add("--fortune-layout", str, None, "Fortune layout")
        self._add("--fortune-icon", str, None, "Fortune icon")
        self._add("--fortune-header", str, None, "Fortune header text")
        self._add("--fortune-footer", str, None, "Fortune footer text")

        # ── 9. Plugin (40+ params) ──
        self._add("--list-plugins", "store_true", False, "List installed plugins")
        self._add("--plugin-path", str, None, "Plugin search path")
        self._add("--plugin-dir", str, None, "Plugin directory")
        self._add("--plugin-enable", str, None, "Enable plugin")
        self._add("--plugin-disable", str, None, "Disable plugin")
        self._add("--plugin-config", str, None, "Plugin config (key=value)")
        self._add("--plugin-option", str, None, "Plugin option")
        self._add("--plugin-setting", str, None, "Plugin setting")
        self._add("--plugin-param", str, None, "Plugin parameter")
        self._add("--plugin-arg", str, None, "Plugin argument")
        self._add("--plugin-key", str, None, "Plugin key")
        self._add("--plugin-value", str, None, "Plugin value")
        self._add("--plugin-timeout", int, 30, "Plugin timeout (seconds)")
        self._add("--plugin-retry", int, 0, "Plugin retry count")
        self._add("--plugin-delay", int, 0, "Plugin delay (seconds)")
        self._add("--plugin-silent", "store_true", None, "Silent plugin loading")
        self._add("--plugin-verbose", "store_true", None, "Verbose plugin loading")
        self._add("--plugin-debug", "store_true", None, "Debug plugin loading")
        self._add("--plugin-no-cache", "store_true", None, "Disable plugin cache")
        self._add("--plugin-reload", "store_true", None, "Reload plugins")
        self._add("--plugin-hot-reload", "store_true", None, "Hot reload plugins")
        self._add("--plugin-info", str, None, "Plugin info")
        self._add("--plugin-status", str, None, "Plugin status")
        self._add("--plugin-version", str, None, "Plugin version")
        self._add("--plugin-check", "store_true", None, "Check plugins")
        self._add("--plugin-test", "store_true", None, "Test plugins")
        self._add("--plugin-dry-run", "store_true", None, "Dry run plugins")
        self._add("--plugin-validate", "store_true", None, "Validate plugins")
        self._add("--plugin-verify", "store_true", None, "Verify plugins")
        self._add("--plugin-safe-mode", "store_true", None, "Plugin safe mode")
        self._add("--plugin-allow", str, None, "Allow plugin permissions")
        self._add("--plugin-deny", str, None, "Deny plugin permissions")
        self._add("--plugin-import", str, None, "Import plugin from file")
        self._add("--import-plugin", str, None, "Import plugin")
        self._add("--plugin-export", str, None, "Export plugin")

        # ── 10. Output (60+ params) ──
        # output format
        self._batch("output", ["format", "mode", "target", "destination", "file", "path", "filename", "stream", "channel", "pipe", "redirect", "append", "truncate", "encoding", "endian", "newline", "eol", "bom", "header", "footer", "template", "layout", "schema", "dtd", "doctype", "style", "theme", "palette", "scheme"], type=str, help_fmt="Output {v}")

        # output details
        self._add("--output-file", str, None, "Write output to file")
        self._add("--output-append", "store_true", None, "Append to output file")
        self._add("--output-no-header", "store_true", None, "Omit output header")
        self._add("--output-no-footer", "store_true", None, "Omit output footer")
        self._add("--output-separator", str, None, "Output section separator")
        self._add("--output-divider", str, None, "Output divider character")
        self._add("--output-rule", str, None, "Output rule character")
        self._add("--output-pager", "store_true", None, "Use pager for output")
        self._add("--output-no-pager", "store_true", None, "Disable pager")

        # json output
        self._batch("json", ["indent", "compact", "sort-keys", "ensure-ascii", "no-trailing-comma", "pretty", "format", "style", "escape-html", "escape-slash", "allow-nan", "skipkeys", "default", "encoder", "decoder", "serializer", "deserializer"], type=str, help_fmt="JSON {v}")
        self._add("--json", "store_true", None, "JSON output")
        self._add("--json-pretty", "store_true", None, "Pretty JSON output")

        # ── 11. Network (20+ params) ──
        self._add("--proxy", str, None, "HTTP proxy URL")
        self._add("--proxy-http", str, None, "HTTP proxy")
        self._add("--proxy-https", str, None, "HTTPS proxy")
        self._add("--proxy-socks", str, None, "SOCKS proxy")
        self._add("--proxy-auth", str, None, "Proxy auth (user:pass)")
        self._add("--proxy-enable", "store_true", None, "Enable proxy")
        self._add("--proxy-disable", "store_true", None, "Disable proxy")
        self._add("--no-proxy", str, None, "No-proxy domains")
        self._add("--network-timeout", int, 10, "Network timeout")
        self._add("--network-retry", int, 3, "Network retries")
        self._add("--network-delay", float, 0.5, "Network retry delay")
        self._add("--network-backoff", float, 2.0, "Network backoff factor")
        self._add("--network-max-retries", int, 5, "Max network retries")
        self._add("--network-connect-timeout", int, 5, "Connect timeout")
        self._add("--network-read-timeout", int, 10, "Read timeout")
        self._add("--network-write-timeout", int, 10, "Write timeout")
        self._add("--user-agent", str, None, "Custom user agent")
        self._add("--dns", str, None, "Custom DNS server")
        self._add("--dns-timeout", int, 5, "DNS timeout")
        self._add("--tls", "store_true", None, "Enable TLS")
        self._add("--no-tls", "store_true", None, "Disable TLS")
        self._add("--tls-verify", "store_true", None, "Verify TLS certs")
        self._add("--no-tls-verify", "store_true", None, "Skip TLS verification")

        # ── 12. Config Commands (20+ params) ──
        self._add("--config-list", "store_true", False, "List config keys")
        self._add("--config-list-file", "store_true", False, "Show config file path")
        self._add("--config-list-all", "store_true", False, "List all config with values")
        self._add("--config-set", str, None, "Set config key=value")
        self._add("--config-set-int", str, None, "Set integer config key=value")
        self._add("--config-set-float", str, None, "Set float config key=value")
        self._add("--config-set-bool", str, None, "Set boolean config key=value")
        self._add("--config-set-array", str, None, "Set array config key=v1,v2,v3")
        self._add("--config-remove", str, None, "Remove config key")
        self._add("--config-path", "store_true", False, "Show config file path")
        self._add("--config-edit", "store_true", False, "Edit config file in editor")
        self._add("--save-config", "store_true", False, "Save current settings to config")
        self._add("--config-export", str, None, "Export config to file")
        self._add("--config-import", str, None, "Import config from file")
        self._add("--config-reset", "store_true", False, "Reset config to defaults")
        self._add("--config-backup", "store_true", None, "Backup config")
        self._add("--config-restore", str, None, "Restore config from backup")
        self._add("--config-show", str, None, "Show specific config value")
        self._add("--config-get", str, None, "Get config value")
        self._add("--config-validate", "store_true", None, "Validate config")

        # ── 13. Debug / Diagnostics ──
        self._add("--debug-level", str, "info", "Debug level: debug, info, warning, error, critical")
        self._add("--debug-file", str, None, "Debug log file")
        self._add("--debug-no-color", "store_true", None, "Debug log without color")
        self._add("--debug-trace", "store_true", None, "Enable trace")
        self._add("--debug-profile", "store_true", None, "Profile execution")
        self._add("--debug-memory", "store_true", None, "Show memory usage")
        self._add("--debug-time", "store_true", None, "Show execution time")
        self._add("--diagnostics", "store_true", None, "Run diagnostics")
        self._add("--check", "store_true", None, "Check configuration")
        self._add("--doctor", "store_true", None, "Run system check")
        self._add("--env-info", "store_true", None, "Show environment info")
        self._add("--sys-info", "store_true", None, "Show system info")
        self._add("--python-info", "store_true", None, "Show Python info")

        # ── 14. Tutorial / Intro ──
        self._add("--tutorial", "store_true", None, "Show tutorial")
        self._add("--examples", "store_true", None, "Show examples")
        self._add("--usage", "store_true", None, "Show usage")
        self._add("--quick-start", "store_true", None, "Quick start guide")
        self._add("--cheatsheet", "store_true", None, "Show cheatsheet")
        self._add("--demo", "store_true", None, "Run demo")
        self._add("--interactive", "store_true", None, "Interactive mode")
        self._add("--wizard", "store_true", None, "Configuration wizard")
        self._add("--setup", "store_true", None, "Run setup")
        self._add("--install", "store_true", None, "Run installer")
        self._add("--init", "store_true", None, "Initialize config")
        self._add("--reset", "store_true", None, "Reset all settings")

        # ── 15. Section colors ──
        sections = ["ascii", "calendar", "fortune", "weather", "header", "footer", "title", "time", "lunar", "section"]
        for sec in sections:
            self._batch(sec, ["color", "bg", "fg", "accent", "highlight", "dim", "bright", "header-color", "header-bg", "title-color", "title-bg", "border-color", "separator-color", "divider-color", "icon-color", "label-color", "value-color"], type=str, help_fmt=f"{sec} {{v}}")

        # ── 16. Save presets ──
        self._batch("preset", ["load", "save", "delete", "list", "export", "import", "name", "file", "path", "format", "overwrite", "protect", "read-only"], type=str, help_fmt="Preset {v}")

        # ── 17. Misc ──
        self._add("--machine-readable", "store_true", None, "Machine-readable output")
        self._add("--no-interactive", "store_true", None, "Non-interactive mode")
        self._add("--yes", "-y", "store_true", None, "Auto-yes to prompts")
        self._add("--force", "store_true", None, "Force operations")
        self._add("--dry-run", "store_true", None, "Dry run (no changes)")
        self._add("--simulate", "store_true", None, "Simulate operations")
        self._add("--strict", "store_true", None, "Strict mode")
        self._add("--permissive", "store_true", None, "Permissive mode")
        self._add("--ignore-errors", "store_true", None, "Ignore errors")
        self._add("--continue-on-error", "store_true", None, "Continue on error")
        self._add("--fail-fast", "store_true", None, "Fail fast on errors")
        self._add("--stop-on-error", "store_true", None, "Stop on first error")
        self._add("--progress", "store_true", None, "Show progress")
        self._add("--no-progress", "store_true", None, "Hide progress")
        self._add("--spinner", "store_true", None, "Show spinner")
        self._add("--no-spinner", "store_true", None, "Hide spinner")
        self._add("--status", "store_true", None, "Show status")
        self._add("--stats", "store_true", None, "Show statistics")
        self._add("--report", "store_true", None, "Generate report")
        self._add("--summary", "store_true", None, "Show summary")
        self._add("--log-level", str, "info", "Log level")
        self._add("--log-file", str, None, "Log file")
        self._add("--log-format", str, None, "Log format")
        self._add("--rotate", "store_true", None, "Rotate display")

    def get_definitions(self) -> List[Dict[str, Any]]:
        return self.arguments

    def count(self) -> int:
        return len(self.arguments)
