"""Generates the 5000+ line today-config.toml template with full comments."""

import textwrap


def _comment(text):
    lines = text.split("\n")
    return "\n".join(["# " + l if l.strip() else "#" for l in lines])


def _section(name, desc):
    """Generate a section header block with description."""
    border = "# " + "=" * 74
    lines = [border]
    lines.append(f"# [{name}]")
    if isinstance(desc, list):
        for d in desc:
            lines.append(f"# {d}")
    else:
        for d in desc.split("\n"):
            lines.append(f"# {d}")
    lines.append(border)
    return "\n".join(lines)


def _param(key, val, desc, unit=""):
    """Generate a detailed commented config line with multi-line description."""
    parts = []
    desc_lines = desc.split("\n")
    for dl in desc_lines:
        extra = f" [{unit}]" if unit else ""
        parts.append(f"# {dl}{extra}")
    if isinstance(val, bool):
        parts.append(f'# {key} = {"true" if val else "false"}')
    elif isinstance(val, str):
        parts.append(f'# {key} = "{val}"')
    elif isinstance(val, list):
        parts.append(f"# {key} = [{', '.join(f'\"{x}\"' for x in val)}]")
    else:
        parts.append(f"# {key} = {val}")
    return "\n".join(parts)


def _subsection(name):
    """Small subsection divider."""
    return f"\n# --- {name} ---\n"


def gen_template() -> str:
    parts = []

    # ── HEADER (35 lines) ──
    parts.append(textwrap.dedent("""\
    # ============================================================================
    # Today CLI — Configuration File (today-config.toml)
    # ============================================================================
    #
    # This file is the primary configuration for the Today CLI tool.
    # All options are commented out by default. To enable an option,
    # simply remove the leading '#' character and adjust the value.
    #
    # Supported value types:
    #   - Strings:     enclosed in double quotes, e.g. "value"
    #   - Integers:    plain numbers, e.g. 42
    #   - Floats:      decimal numbers, e.g. 3.14
    #   - Booleans:    true or false (lowercase, no quotes)
    #   - Arrays:      comma-separated in square brackets, e.g. ["a", "b"]
    #
    # Configuration priority (highest to lowest):
    #   1. Command-line arguments (flags passed at runtime)
    #   2. today-config.toml in the executable directory (portable mode)
    #   3. ~/.today/today-config.toml (user home directory)
    #   4. Built-in default values (compiled into the application)
    #
    # Plugin system:
    #   - Third-party extensions use the .today manifest format
    #   - Place .today files alongside today-config.toml or in ~/.today/plugins/
    #   - Each plugin has its own configuration section under [plugin-config]
    #
    # Quick start:
    #   1. Uncomment the options you want to change
    #   2. Adjust values to your preference
    #   3. Save and re-run 'today'
    #   4. Use 'today --config-set key=value' for quick changes
    #
    # For a complete list of all available CLI options:
    #   today --help-all
    #
    # For detailed documentation:
    #   https://opencode.ai
    #
    # ============================================================================
    #
    """))

    # ── [display] section (200+ lines) ──
    parts.append(_section("display", [
        "Output display and appearance settings.",
        "",
        "Controls how the Today CLI output looks: colors, borders, alignment,",
        "spacing, icons, fonts, and overall visual theme across all sections.",
        "",
        "Each option can also be set via a corresponding CLI flag,",
        "which takes precedence over this configuration file.",
    ]))
    parts.append("")
    parts.append("[display]\n")

    display_items = [
        # (key, value, description, unit)
        ("ascii-font", "tarty1",
         "ASCII art font name used for rendering the 'Today' banner.\n"
         "Run 'today --list-fonts' to see all available fonts.\n"
         "The default tarty1 provides a clean, modern look.", "string"),
        ("color_theme", "auto",
         "Overall color theme for the entire output.\n"
         "- auto:      Follow system/browser dark/light mode\n"
         "- dark:      Dark background with light text\n"
         "- light:     Light background with dark text\n"
         "- high-contrast:  Maximum contrast for accessibility", "string"),
        ("color_scheme", "default",
         "Named color scheme that applies coordinated colors.\n"
         "Options: default, nord, dracula, solarized, monokai,\n"
         "gruvbox, catppuccin, tokyo-night, one-dark, ayu,\n"
         "github, material, cyberpunk, synthwave, forest, ocean,\n"
         "sunset, nord-light, dracula-light, tokyo-night-light.\n"
         "Custom palettes can be defined via color_palette.", "string"),
        ("color_mode", "auto",
         "Color rendering mode based on terminal capabilities.\n"
         "- auto:      Detect and use best available mode\n"
         "- 16:        Basic 16-color ANSI terminal\n"
         "- 256:       256-color extended palette\n"
         "- truecolor: 24-bit true color (16.7 million colors)\n"
         "- mono:      Monochrome / no color (grayscale only)", "string"),
        ("color_depth", "auto",
         "Explicit color depth override.\n"
         "- auto:      Automatically detected from terminal\n"
         "- 4bit:      Standard ANSI 16 colors\n"
         "- 8bit:      256-color palette mode\n"
         "- 24bit:     True color (24-bit) mode", "string"),
        ("color_palette", "",
         "Custom color palette definition.\n"
         "Format: comma-separated hex colors or color names.\n"
         "Example: ['#ff0000', '#00ff00', '#0000ff']\n"
         "Leave empty to use the selected color_scheme.", "string"),
        ("icon_style", "default",
         "Visual style for icons and emojis throughout the output.\n"
         "- default:    Standard colorful emoji icons\n"
         "- simple:     Minimalist monochrome icons\n"
         "- detailed:   More detailed/ornate icon variants\n"
         "- minimal:    Bare minimum icon indicators\n"
         "- colorful:   Extra vibrant, colorful icons\n"
         "- monochrome: Single-color icons (uses terminal foreground)", "string"),
        ("icon_set", "default",
         "Icon set/collection to use.\n"
         "- default:  Built-in standard icon set\n"
         "- weather:  Weather-specific detailed icons\n"
         "- nature:   Nature-themed icon variations\n"
         "- simple:   Minimal ASCII/unicode symbols\n"
         "Third-party icon sets can be installed as plugins.", "string"),
        ("icon_size", "normal",
         "Relative size of icons displayed in output.\n"
         "- small:  Compact icons (good for narrow terminals)\n"
         "- normal: Standard icon size\n"
         "- large:  Larger, more prominent icons", "string"),
        ("icon_color", "",
         "Override color for all icons.\n"
         "Leave empty for default (theme-aware) coloring.\n"
         "Supports: named colors, hex codes, RGB values.\n"
         "Example: 'cyan', '#00ffff', or 'rgb(0,255,255)'.", "string"),
        ("show_icons", True,
         "Master switch for all icon/emoji display.\n"
         "Set to false to remove all decorative icons.\n"
         "Equivalent to CLI flag --no-icons or --no-emoji.", "bool"),
        ("show_lunar", True,
         "Show Chinese lunar calendar information.\n"
         "When enabled, displays lunar year, month, day,\n"
         "and zodiac animal below the calendar grid.", "bool"),
        ("show_time", True,
         "Show current time in the calendar header.\n"
         "Displays hours:minutes:seconds along with region\n"
         "and timezone information.", "bool"),
        ("show_seconds", True,
         "Whether to display seconds in the time display.\n"
         "When false, shows only hours and minutes (HH:MM).", "bool"),
        ("show_ampm", False,
         "Use 12-hour format with AM/PM indicator.\n"
         "Only applies when time_format is set to '12h'.\n"
         "When false, uses 24-hour format.", "bool"),
        ("show_timezone", True,
         "Show timezone label alongside the current time.\n"
         "Displays the timezone name (e.g., 'Local', 'CST').", "bool"),
        ("order", "ascii,calendar,fortune,weather",
         "Display order of major sections.\n"
         "Comma-separated list of section names.\n"
         "Available sections: ascii, calendar, fortune, weather\n"
         "The order determines top-to-bottom display sequence.", "string"),
        ("border_style", "none",
         "Global border style for section containers.\n"
         "- none:    No borders (clean, minimal look)\n"
         "- single:  Single-line box borders\n"
         "- double:  Double-line box borders\n"
         "- heavy:   Thick/heavy line borders\n"
         "- rounded: Single-line with rounded corners\n"
         "- dotted:  Dotted/dashed line borders\n"
         "- ascii:   Pure ASCII character borders", "string"),
        ("border_color", "",
         "Color override for all section borders.\n"
         "Leave empty for theme-based default coloring.\n"
         "Supports named colors, hex codes, or RGB values.", "string"),
        ("border_width", 1,
         "Thickness of section borders in characters.\n"
         "Values: 1 (thin) to 5 (very thick).\n"
         "Only applies when border_style is not 'none'.", "int"),
        ("border_char", "",
         "Custom character to use for border lines.\n"
         "Overrides the border_style with a single character.\n"
         "Example: '*' for star borders, '#' for hash borders.\n"
         "Leave empty to use the selected border_style's default.", "string"),
        ("width", 0,
         "Maximum output width in characters.\n"
         "0 means auto-detect from terminal width.\n"
         "Use a fixed value for consistent output width\n"
         "across different terminal sizes.", "int"),
        ("height", 0,
         "Maximum output height in characters.\n"
         "0 means auto-detect or unlimited.\n"
         "Useful for fixed-size output windows.", "int"),
        ("align", "left",
         "Horizontal text alignment for all sections.\n"
         "- left:   Left-aligned (default)\n"
         "- center: Centered within available width\n"
         "- right:  Right-aligned\n"
         "- justify:  Justified to full width", "string"),
        ("padding", 0,
         "Inner padding (in characters) inside section borders.\n"
         "Adds blank space between border and section content.\n"
         "Only visible when border_style is not 'none'.", "int"),
        ("margin", 0,
         "Outer margin (in characters) around each section.\n"
         "Adds blank space between adjacent sections.\n"
         "Useful for creating visual separation.", "int"),
        ("spacing", 1,
         "Number of blank lines between sections.\n"
         "Controls vertical spacing in the output.\n"
         "Minimum 0 (no spacing) to large values.", "int"),
        ("compact", False,
         "Enable compact display mode.\n"
         "Removes extra spacing, padding, and decorative elements.\n"
         "Useful for narrow terminals or dense information display.\n"
         "Equivalent to CLI flag --compact.", "bool"),
        ("section_header", True,
         "Show header labels for each section.\n"
         "When true, sections have descriptive headers.\n"
         "When false, sections render without headers.", "bool"),
        ("section_separator", True,
         "Show visual separators between sections.\n"
         "Separators are horizontal lines between section outputs.\n"
         "When false, sections directly follow one another.", "bool"),
        ("separator_char", "─",
         "Character used for section separators.\n"
         "This is a single Unicode character repeated across the width.\n"
         "Common choices: '─', '━', '═', '─', '-', '~', '·'.", "string"),
        ("divider_char", "━",
         "Character used for prominent dividers.\n"
         "Similar to separator_char but used for stronger visual breaks.\n"
         "Common choices: '━', '═', '▬', '█', '░'.", "string"),
        ("show_week_numbers", False,
         "Show week number column in the calendar.\n"
         "Week numbers follow ISO 8601 (Monday start) or\n"
         "US convention (Sunday start) based on week_start.", "bool"),
        ("week_number_style", "simple",
         "Visual style for week numbers.\n"
         "- simple:    Bare numeric value\n"
         "- detailed:  Padded with 'W' prefix\n"
         "- bracketed: Wrapped in brackets [1]", "string"),
        ("header_spacing", 1,
         "Blank lines between section header and content.\n"
         "Controls vertical space after section titles.\n"
         "Minimum 0 to 3 recommended.", "int"),
        ("footer_spacing", 0,
         "Blank lines after section content before next section.\n"
         "Controls vertical space before next section.", "int"),
        ("indent_size", 2,
         "Number of spaces for section content indentation.\n"
         "Affects how deeply content is indented within sections.", "int"),
        ("wrap_width", 0,
         "Word wrap width for long text sections.\n"
         "0 means no wrapping (use terminal width).\n"
         "Set a positive value to force wrapping at that column.", "int"),
        ("truncate_lines", 0,
         "Maximum number of lines to show per section.\n"
         "0 means show all lines.\n"
         "Useful for limiting output space.", "int"),
        ("ellipsis", "…",
         "Character used when content is truncated.\n"
         "Displayed at the end of truncated lines.\n"
         "Common choices: '…', '...', '>>>', '->'.", "string"),
        ("column_gap", 2,
         "Gap between columns in multi-column layouts.\n"
         "Number of spaces between adjacent columns.", "int"),
        ("max_section_width", 0,
         "Maximum width for any single section.\n"
         "0 means use global width setting.\n"
         "Useful when a section needs different width constraints.", "int"),
        ("min_section_width", 0, "Minimum width for any section.\n0 = no minimum.", "int"),
        ("section_header_style", "default", "Section header style: default, minimal, decorated, bracketed.", "string"),
        ("section_header_color", "", "Section header text color.", "string"),
        ("section_header_bg", "", "Section header background color.", "string"),
        ("section_header_align", "left", "Section header alignment.", "string"),
        ("section_header_bold", True, "Bold section header text.", "bool"),
        ("section_header_underline", False, "Underline section headers.", "bool"),
        ("section_header_icon", True, "Show icon in section headers.", "bool"),
        ("section_footer_style", "none", "Section footer style: none, line, dashed, dotted.", "string"),
        ("section_footer_char", "─", "Section footer line character.", "string"),
        ("section_footer_color", "", "Section footer line color.", "string"),
        ("section_numbering", False, "Show section numbers.", "bool"),
        ("section_number_style", "1.", "Section number format/suffix.", "string"),
        ("section_number_color", "", "Section number color.", "string"),
        ("section_indent", 0, "Extra indentation for all section content.", "int"),
        ("box_drawing_chars", True, "Use Unicode box-drawing characters for borders.", "bool"),
        ("line_drawing_chars", True, "Use Unicode line-drawing characters.", "bool"),
        ("proportional_font", False, "Content optimized for proportional fonts.", "bool"),
        ("char_spacing", 0, "Extra character spacing in output.", "int"),
        ("line_height", 1.0, "Line height multiplier (affects vertical rhythm).", "float"),
        ("word_spacing", 1, "Extra space between words.", "int"),
        ("justify_last_line", False, "Justify the last line of paragraphs.", "bool"),
        ("hyphenation", False, "Enable hyphenation for justified text.", "bool"),
        ("tab_width", 4, "Number of spaces per tab stop.", "int"),
        ("display_eol", "lf", "End-of-line style: lf, crlf, cr.", "string"),
        ("display_bom", False, "Include UTF-8 BOM in output.", "bool"),
        ("display_encoding", "utf-8", "Output file encoding.", "string"),
        ("theme_variant", "", "Color theme variant for fine-tuning.\n"
         "Some themes have light/dark variants.", "string"),
        ("theme_contrast", "normal", "Theme contrast adjustment: low, normal, high.", "string"),
        ("theme_saturation", "normal", "Theme saturation: desaturated, normal, saturated.", "string"),
        ("theme_brightness", "normal", "Theme brightness: dim, normal, bright.", "string"),
        ("theme_temperature", "neutral", "Theme color temperature: warm, neutral, cool.", "string"),
    ]
    for k, v, d, u in display_items:
        parts.append(_param(k, v, d, u))
        parts.append("")

    # ── [display.ascii] section (400+ lines) ──
    parts.append(_section("display.ascii", [
        "ASCII art rendering settings.",
        "",
        "Controls every aspect of ASCII art generation: fonts, gradients,",
        "colors, effects, layout, borders, and character sets.",
        "",
        "The ASCII art section displays the 'Today' banner using figlet",
        "fonts with optional gradient coloring and visual effects.",
    ]))
    parts.append("")
    parts.append("[display.ascii]\n")

    ascii_groups = [
        # (group_name, items)
        ("Font Settings", [
            ("font_family", "",
             "ASCII font family name.\nLeave empty for default font selection.\n"
             "Overrides the global ascii-font setting for fine-grained control.", "string"),
            ("font_weight", "normal",
             "Font weight/variant.\n"
             "- normal: Standard weight\n"
             "- bold:   Bold/heavier rendering\n"
             "- light:  Light/thinner rendering\n"
             "Not all fonts support weight variations.", "string"),
            ("font_width", "",
             "Font width override.\n"
             "Some fonts have multiple width variants (condensed, extended).\n"
             "Leave empty for default width.", "string"),
            ("font_height", "",
             "Font height override.\n"
             "Adjusts the vertical size of the rendered text.\n"
             "Leave empty for the font's default height.", "string"),
            ("font_size", 0,
             "Explicit font size (0 = font default).\n"
             "Some fonts support multiple sizes.\n"
             "Not all figlet fonts are scalable.", "int"),
            ("font_stretch", "normal",
             "Font stretch variant.\n"
             "- normal:    Default character spacing\n"
             "- condensed: Narrower characters\n"
             "- expanded:  Wider characters", "string"),
            ("font_style", "normal",
             "Font style variant.\n"
             "- normal: Regular upright characters\n"
             "- italic: Slanted/italic characters\n"
             "- oblique: Oblique/slanted characters\n"
             "Not all fonts support style variations.", "string"),
            ("font_variant", "normal",
             "Font variant.\n"
             "- normal:     Standard lowercase\n"
             "- small-caps: Small capital letters", "string"),
            ("font_smooth", True,
             "Enable font smoothing/anti-aliasing.\n"
             "Applies subtle character adjustments for smoother appearance.\n"
             "May slightly reduce sharpness but improves readability.", "bool"),
            ("font_shadow", False,
             "Enable drop shadow effect on rendered text.\n"
             "Creates a offset shadow copy of the text.\n"
             "Shadow color can be customized via shadow_color.", "bool"),
            ("font_3d", False,
             "Enable 3D extrusion effect on text.\n"
             "Creates a pseudo-3D appearance with depth lines.\n"
             "May not work with all fonts.", "bool"),
            ("font_shadow_color", "",
             "Color for the font shadow effect.\n"
             "Leave empty for auto-detected shadow color.\n"
             "Only applies when font_shadow is enabled.", "string"),
            ("font_shadow_offset_x", 1,
             "Horizontal shadow offset in characters.\n"
             "Positive values cast shadow to the right.\n"
             "Negative values cast shadow to the left.", "int"),
            ("font_shadow_offset_y", 1,
             "Vertical shadow offset in characters.\n"
             "Positive values cast shadow downward.\n"
             "Negative values cast shadow upward.", "int"),
            ("font_shadow_blur", 0,
             "Shadow blur radius (0 = no blur).\n"
             "Higher values create softer, more diffused shadows.\n"
             "Values: 0 (sharp) to 5 (very soft).", "int"),
            ("font_shadow_opacity", 0.5,
             "Shadow opacity/transparency.\n"
             "0.0 = fully transparent (invisible).\n"
             "1.0 = fully opaque (solid).", "float"),
            ("font_slant", 0,
             "Font slant angle in degrees.\n"
             "Positive values slant forward (italic-like).\n"
             "Negative values slant backward.\n"
             "Range: -45 to +45 degrees (0 = upright).", "int"),
            ("font_baseline", 0,
             "Font baseline offset in characters.\n"
             "Shifts the text vertically relative to its normal position.\n"
             "Positive = upward, Negative = downward.", "int"),
            ("font_leading", 0,
             "Line leading (space between lines).\n"
             "Additional vertical space between lines of multi-line text.\n"
             "Positive values add space, negative values reduce it.", "int"),
            ("font_tracking", 0,
             "Letter tracking (space between characters).\n"
             "Additional horizontal space between individual characters.\n"
             "Positive values spread characters apart.", "int"),
            ("font_kerning", True,
             "Enable font kerning (character pair spacing).\n"
             "Automatically adjusts spacing between specific character pairs\n"
             "for more visually pleasing results.", "bool"),
            ("font_spacing", 0,
             "Extra character spacing override.\n"
             "Adds constant spacing between all characters.\n"
             "Overrides font_tracking when set.", "int"),
            ("font_scale", 1.0,
             "Global font scale factor.\n"
             "Multiplies the font's natural size.\n"
             "2.0 = double size, 0.5 = half size.", "float"),
            ("font_density", 0.5,
             "Character density threshold for shade mapping.\n"
             "Controls how solid vs. empty the characters appear.\n"
             "0.0 = all empty, 1.0 = all solid.\n"
             "Only applies when using density-based character sets.", "float"),
            ("font_bold", False,
             "Bold font rendering (if supported by the font).\n"
             "Typically renders characters with heavier strokes.", "bool"),
            ("font_italic", False,
             "Italic font rendering (if supported).\n"
             "Renders characters with a rightward slant.", "bool"),
            ("font_underline", False,
             "Underline the rendered text.\n"
             "Adds a line beneath each line of text.", "bool"),
            ("font_strikethrough", False,
             "Strikethrough the rendered text.\n"
             "Adds a line through the middle of the text.", "bool"),
            ("font_blink", False,
             "Blinking font effect (terminal-dependent).\n"
             "Causes the rendered text to blink on/off.\n"
             "Not supported by all terminals.", "bool"),
            ("font_color", "",
             "Font foreground color override.\n"
             "When set, overrides gradient coloring with a solid color.\n"
             "Supports: named colors, hex codes, RGB.", "string"),
            ("font_bg", "",
             "Font background color override.\n"
             "Sets the background color behind the ASCII art.\n"
             "Leave empty for transparent background.", "string"),
        ]),
        ("Gradient Settings", [
            ("gradient_enabled", True,
             "Master switch for gradient color effects.\n"
             "When enabled, ASCII art is colored with smooth color transitions.\n"
             "When disabled, uses solid color (or terminal default).", "bool"),
            ("gradient_mode", "char",
             "Gradient application mode.\n"
             "- char:     Per-character gradient (smooth)\n"
             "- line:     Per-line gradient (striped)\n"
             "- word:     Per-word gradient (chunky)\n"
             "- solid:    Single solid color (no gradient)\n"
             "- rainbow:  Full rainbow spectrum\n"
             "- random:   Random color per character", "string"),
            ("gradient_theme", "warm_cool",
             "Named gradient color theme.\n"
             "Determines which colors the gradient transitions through.\n"
             "Built-in themes: warm_cool, fire, ocean, forest, sunset,\n"
             "aurora, neon, pastel, monochrome, gold, silver, copper,\n"
             "midnight, dawn, tropical, arctic, candy, galaxy, lava,\n"
             "mint, peach, plum, sky, emerald, ruby, sapphire, amethyst,\n"
             "topaz, coral, jade, rose, steel, bronze, chrome.", "string"),
            ("gradient_direction", "horizontal",
             "Direction of the gradient color transition.\n"
             "- horizontal: Left to right\n"
             "- vertical:   Top to bottom\n"
             "- diagonal:   Top-left to bottom-right\n"
             "- radial:     Center to edges (circular)", "string"),
            ("gradient_style", "linear",
             "Gradient curve/style.\n"
             "- linear:  Straight line transition\n"
             "- radial:  Circular gradient from center\n"
             "- conic:   Angular/conic gradient (around center)\n"
             "- bezier:  Custom bezier curve transition", "string"),
            ("gradient_palette", "",
             "Custom gradient color palette override.\n"
             "Comma-separated list of 2-8 color values.\n"
             "Example: '#ff0000', '#ffff00', '#00ff00'\n"
             "Overrides gradient_theme when set.", "string"),
            ("gradient_scheme", "",
             "Named gradient scheme/mode.\n"
             "Alternative to gradient_palette for predefined schemes.\n"
             "Leave empty to use the theme's default scheme.", "string"),
            ("gradient_profile", "",
             "Gradient intensity profile.\n"
             "Controls how color intensity varies across the gradient.\n"
             "Options: linear, ease-in, ease-out, ease-in-out, bounce.", "string"),
            ("gradient_blend", "normal",
             "Gradient color blend mode.\n"
             "- normal:   Standard color mixing\n"
             "- multiply: Multiplicative color blending\n"
             "- screen:   Screen/lighten blending\n"
             "- overlay:  Overlay blending (preserves contrast)", "string"),
            ("gradient_dither", False,
             "Enable dithering for gradient color transitions.\n"
             "Creates a textured appearance in color transitions.\n"
             "Useful for terminals with limited color support.", "bool"),
            ("gradient_smooth", True,
             "Smooth gradient interpolation.\n"
             "When enabled, colors transition smoothly between steps.\n"
             "When disabled, uses stepped/banded transitions.", "bool"),
            ("gradient_repeat", 1,
             "Number of times the gradient pattern repeats.\n"
             "1 = single gradient across the full text.\n"
             "2+ = multiple gradient cycles.", "int"),
            ("gradient_mirror", False,
             "Mirror the gradient pattern.\n"
             "When enabled, the gradient goes forward then reverses.\n"
             "Creates a symmetrical gradient effect.", "bool"),
            ("gradient_stretch", 1.0,
             "Stretch/squash factor for the gradient pattern.\n"
             "Values > 1.0 stretch the pattern.\n"
             "Values < 1.0 compress the pattern.", "float"),
            ("gradient_offset", 0,
             "Offset the start position of the gradient.\n"
             "Shifts the gradient pattern by this many characters.\n"
             "Useful for aligning gradients across multiple lines.", "int"),
            ("gradient_speed", 1.0,
             "Animation speed for animated gradients.\n"
             "Controls how fast the gradient colors shift over time.\n"
             "Only applies in animation/animated rendering modes.", "float"),
            ("gradient_fps", 30,
             "Target frame rate for gradient animations.\n"
             "Higher values = smoother but more CPU intensive.\n"
             "Standard values: 15, 24, 30, 60.", "int"),
            ("gradient_steps", 256,
             "Number of color steps in the gradient.\n"
             "Higher values = smoother transitions.\n"
             "Lower values = more banded/stepped appearance.\n"
             "Range: 2 to 65536.", "int"),
            ("gradient_layers", 1,
             "Number of stacked gradient layers.\n"
             "Multiple layers can create complex color effects.\n"
             "Each layer adds another gradient pass.", "int"),
            ("gradient_angle", 0,
             "Gradient angle in degrees (for directional gradients).\n"
             "0 = horizontal, 90 = vertical, 45 = diagonal.\n"
             "Only applies when direction is not 'radial'.", "int"),
            ("gradient_origin", "center",
             "Gradient origin point (for radial gradients).\n"
             "Options: center, top-left, top, top-right, left,\n"
             "right, bottom-left, bottom, bottom-right.", "string"),
            ("gradient_start", "",
             "Explicit gradient start color.\n"
             "Overrides the first color of the theme/palette.\n"
             "Supports: named colors, hex codes, RGB.", "string"),
            ("gradient_end", "",
             "Explicit gradient end color.\n"
             "Overrides the last color of the theme/palette.\n"
             "Supports: named colors, hex codes, RGB.", "string"),
            ("gradient_color1", "", "Gradient color slot 1 (overrides first palette color).", "string"),
            ("gradient_color2", "", "Gradient color slot 2 (overrides second palette color).", "string"),
            ("gradient_color3", "", "Gradient color slot 3 (overrides third palette color).", "string"),
            ("gradient_color4", "", "Gradient color slot 4 (overrides fourth palette color).", "string"),
            ("gradient_color5", "", "Gradient color slot 5 (overrides fifth palette color).", "string"),
            ("gradient_midpoint", 0.5,
             "Gradient midpoint position (0.0 to 1.0).\n"
             "Controls where the middle color transition occurs.\n"
             "0.0 = start, 0.5 = middle, 1.0 = end.", "float"),
            ("gradient_softness", 0.5,
             "Gradient edge softness (0.0 to 1.0).\n"
             "Controls how gradually colors blend at transition points.\n"
             "0.0 = hard edges, 1.0 = very soft transitions.", "float"),
            ("gradient_intensity", 1.0,
             "Gradient color intensity (0.0 to 1.0).\n"
             "Multiplier for color saturation and brightness.\n"
             "0.0 = grayscale, 1.0 = full intensity.", "float"),
            ("gradient_opacity", 1.0,
             "Gradient opacity (0.0 to 1.0).\n"
             "Controls visibility/transparency of the gradient.\n"
             "0.0 = invisible, 1.0 = fully opaque.", "float"),
            ("gradient_saturation", 1.0,
             "Gradient color saturation (0.0 to 1.0).\n"
             "0.0 = fully desaturated (grayscale).\n"
             "1.0 = fully saturated (vibrant colors).", "float"),
            ("gradient_brightness", 1.0,
             "Gradient brightness (0.0 to 1.0).\n"
             "0.0 = black/dark, 0.5 = normal, 1.0 = bright.", "float"),
            ("gradient_contrast", 1.0,
             "Gradient contrast (0.0 to 2.0).\n"
             "Controls the difference between light and dark areas.\n"
             "1.0 = normal, >1.0 = higher contrast.", "float"),
            ("gradient_colors", ["red", "yellow", "green", "cyan", "blue", "magenta"],
             "Default gradient color list (fallback palette).\n"
             "Used when no theme or palette is specified.\n"
             "Each element is a color name or hex code.", "array"),
        ]),
        ("Render Settings", [
            ("render_method", "auto",
             "ASCII rendering method/engine selector.\n"
             "- auto:      Best available method\n"
             "- figlet:    Use figlet directly\n"
             "- pyfiglet:  Use Python's pyfiglet library\n"
             "- custom:    Custom renderer", "string"),
            ("render_engine", "pyfiglet",
             "Specific rendering engine name.\n"
             "Determines which backend renders the ASCII text.\n"
             "Default: pyfiglet (Python-based figlet).", "string"),
            ("render_backend", "auto",
             "Render backend/driver.\n"
             "Specifies the low-level rendering implementation.", "string"),
            ("render_quality", 100,
             "Render quality percentage (1-100).\n"
             "Higher values produce better-looking output.\n"
             "Lower values may render faster.", "int"),
            ("render_speed", 0,
             "Render speed optimization level.\n"
             "0 = no optimization (highest quality).\n"
             "Higher values = faster but potentially lower quality.", "int"),
            ("render_threads", 0,
             "Number of render threads (0 = auto-detect).\n"
             "Multi-threaded rendering for large text.\n"
             "Set to 1 for single-threaded rendering.", "int"),
            ("render_buffer", 4096,
             "Render internal buffer size in bytes.\n"
             "Larger buffers can handle bigger text.\n"
             "Minimum: 1024, Maximum: 65536.", "int"),
            ("render_cache", True,
             "Cache rendered ASCII output for reuse.\n"
             "Improves performance when rendering the same text multiple times.\n"
             "Cache is invalidated when settings change.", "bool"),
            ("render_dpi", 72,
             "Render DPI (dots per inch) for scaling calculations.\n"
             "Affects how font sizes translate to character cells.\n"
             "Standard values: 72, 96, 300.", "int"),
            ("render_antialias", True,
             "Enable anti-aliasing in character selection.\n"
             "Produces smoother curves in rendered text.\n"
             "May use more character detail levels.", "bool"),
            ("render_threshold", 128,
             "Character selection threshold (0-255).\n"
             "Controls which characters are selected for filling.\n"
             "Higher values use more solid characters.", "int"),
            ("render_tolerance", 0.1,
             "Color matching tolerance for character selection.\n"
             "Higher tolerance allows more character substitutions.\n"
             "Range: 0.0 (exact) to 1.0 (very tolerant).", "float"),
            ("render_precision", 2,
             "Rendering precision (decimal places).\n"
             "Controls numerical precision in render calculations.\n"
             "Higher values = more accurate but slower.", "int"),
            ("render_iterations", 1,
             "Number of render quality passes.\n"
             "Multiple passes can improve output quality.\n"
             "Each pass refines the previous result.", "int"),
            ("render_passes", 1,
             "Number of render processing passes.\n"
             "Similar to iterations but for post-processing.\n"
             "Each pass applies another processing stage.", "int"),
        ]),
        ("Character Set", [
            ("char_set", "default",
             "Character set for ASCII rendering.\n"
             "- default:  Standard ASCII characters\n"
             "- blocks:   Block/shade characters (░▒▓█)\n"
             "- shades:   Graduated shade characters\n"
             "- braille:  Braille dot patterns\n"
             "- cjk:      CJK ideographic characters\n"
             "- ascii-only: Pure ASCII (7-bit) characters only", "string"),
            ("char_map", "",
             "Custom character mapping definition.\n"
             "Maps brightness levels to specific characters.\n"
             "Format: 'darkest_char,middle_char,brightest_char'.\n"
             "Example: ' .,-:=+*#%@' (dark to light).", "string"),
            ("char_table", "",
             "Complete character lookup table.\n"
             "Defines all characters used for rendering (256 levels).\n"
             "Overrides char_set when specified.", "string"),
            ("char_density", 0.5,
             "Character density (0.0 to 1.0).\n"
             "Controls how filled characters appear.\n"
             "0.0 = uses mostly empty chars, 1.0 = solid chars.", "float"),
            ("char_range", "32-126",
             "ASCII code range for character selection.\n"
             "Format: start-end (e.g., '32-126' for printable ASCII).\n"
             "Higher codes = more symbols and special chars.", "string"),
            ("char_min", 32,
             "Minimum character code for selection.\n"
             "32 = space (first printable).\n"
             "Codes below 32 are control characters.", "int"),
            ("char_max", 126,
             "Maximum character code for selection.\n"
             "126 = tilde '~' (last printable ASCII).\n"
             "Can go higher for extended ASCII/Unicode.", "int"),
            ("char_black", "█",
             "Character used for black/dark areas (full fill).\n"
             "Typically a solid block character.\n"
             "Common: '█', '@', '#', 'M'.", "string"),
            ("char_white", " ",
             "Character used for white/empty areas.\n"
             "Typically a space for background.\n"
             "Common: ' ', '.', '·'.", "string"),
            ("char_fill", "█",
             "Character used for filled/foreground areas.\n"
             "Used when rendering solid shapes.\n", "string"),
            ("char_empty", " ",
             "Character used for empty/background areas.\n", "string"),
            ("char_shade", "▓",
             "Character used for medium shading.\n"
             "Between empty and full fill.\n"
             "Common: '▓', '▒', '░'.", "string"),
            ("char_dot", "·",
             "Character used for fine dots/details.\n"
             "Smallest visible character marker.", "string"),
            ("char_block", "█",
             "Full block character for solid fill areas.\n", "string"),
            ("char_half", "▌",
             "Half block character for partial fills.\n"
             "Can be left/right half blocks.", "string"),
            ("char_quarter", "▖",
             "Quarter block character for fine fills.\n"
             "Part of the block element set.", "string"),
            ("char_solid", "█",
             "Solid block character (most filled).\n", "string"),
            ("char_outline", "░",
             "Character used for outline/border areas.\n"
             "Light shade character for edges.", "string"),
            ("char_custom", "",
             "Custom character override set.\n"
             "Completely replaces the character set.\n"
             "Must be set to a string of characters, darkest to lightest.\n"
             "Example: '@%#*+=-:. ' (10 characters).", "string"),
            ("char_invert", False,
             "Invert the character mapping.\n"
             "Light areas use dark chars and vice versa.\n"
             "Creates a negative/reversed image effect.", "bool"),
            ("char_reverse", False,
             "Reverse character order in the set.\n"
             "Uses the character set in reverse order.\n"
             "Combined effect with char_invert for variations.", "bool"),
            ("char_bright", False,
             "Use bright/dark character variant.\n"
             "Switches to alternative character brightness level.", "bool"),
            ("char_dim", False,
             "Dim characters (reduce perceived brightness).\n"
             "Useful for backgrounds or subtle effects.", "bool"),
        ]),
        ("Visual Effects", [
            ("effect", "none",
             "Primary visual effect applied to ASCII art.\n"
             "- none:      No effect\n"
             "- shadow:    Drop shadow behind text\n"
             "- glow:      Outer glow around text\n"
             "- outline:   Text outline/stroke\n"
             "- neon:      Neon glow tube effect\n"
             "- retro:     Retro/vintage terminal look\n"
             "- matrix:    Matrix digital rain style\n"
             "- rain:      Rain drops effect\n"
             "- fire:      Flame/fire effect\n"
             "- smoke:     Smoke/wisp effect\n"
             "- wave:      Wave distortion effect\n"
             "- pulse:     Pulsing brightness effect\n"
             "- breathe:   Breathing opacity effect\n"
             "- sparkle:   Sparkle/twinkle effect\n"
             "- glitch:    Digital glitch/distortion\n"
             "- static:    TV static/noise effect\n"
             "- scanline:  CRT scanline overlay\n"
             "- vignette:  Edge darkening vignette", "string"),
            ("effect_shadow", False, "Enable shadow effect independently.", "bool"),
            ("effect_glow", False, "Enable glow effect independently.", "bool"),
            ("effect_outline", False, "Enable outline/stroke effect.", "bool"),
            ("effect_neon", False, "Enable neon tube glow effect.", "bool"),
            ("effect_retro", False, "Enable retro terminal effect.", "bool"),
            ("effect_matrix", False, "Enable matrix digital rain.", "bool"),
            ("effect_glitch", False, "Enable digital glitch effect.", "bool"),
            ("effect_wave", False, "Enable wave distortion effect.", "bool"),
            ("effect_pulse", False, "Enable pulse animation effect.", "bool"),
            ("effect_sparkle", False, "Enable sparkle/twinkle effect.", "bool"),
            ("effect_scanline", False, "Enable CRT scanline overlay.", "bool"),
            ("effect_vignette", False, "Enable vignette darkening at edges.", "bool"),
            ("effect_intensity", 0.5,
             "Effect intensity (0.0 to 1.0).\n"
             "Controls how prominent the effect appears.\n"
             "0.0 = subtle, 1.0 = very strong.", "float"),
            ("effect_speed", 1.0,
             "Effect animation speed multiplier.\n"
             "1.0 = normal speed. 2.0 = double speed.\n"
             "Only applies to animated effects.", "float"),
            ("effect_color", "",
             "Effect color override.\n"
             "Sets the primary color for the visual effect.\n"
             "Leave empty for effect-specific default color.", "string"),
        ]),
        ("Transform Settings", [
            ("flip", False, "Flip the ASCII art vertically (upside down).", "bool"),
            ("mirror", False, "Mirror/reverse the ASCII art horizontally.", "bool"),
            ("flip_x", False, "Flip along the X axis (horizontal flip).", "bool"),
            ("flip_y", False, "Flip along the Y axis (vertical flip).", "bool"),
            ("rotate", 0.0, "Rotation angle in degrees (0-360).\nOnly rectangular rotation (90 degree increments) supported.", "float"),
            ("scale", 1.0, "Scale/resize multiplier.\n1.0 = original size, 2.0 = double, 0.5 = half.", "float"),
            ("scale_x", 1.0, "Horizontal scale factor (width stretch/compress).", "float"),
            ("scale_y", 1.0, "Vertical scale factor (height stretch/compress).", "float"),
            ("shear_x", 0.0, "Horizontal shear/skew factor.\nPositive = right skew, Negative = left skew.", "float"),
            ("shear_y", 0.0, "Vertical shear/skew factor.", "float"),
            ("translate_x", 0, "Horizontal translation/shift in characters.", "int"),
            ("translate_y", 0, "Vertical translation/shift in characters.", "int"),
        ]),
        ("Layout Settings", [
            ("layout_width", 0, "ASCII art layout width in chars (0 = auto).", "int"),
            ("layout_height", 0, "ASCII art layout height in chars (0 = auto).", "int"),
            ("layout_x", 0, "X position offset within the layout area.", "int"),
            ("layout_y", 0, "Y position offset within the layout area.", "int"),
            ("layout_offset_x", 0, "Horizontal offset adjustment.", "int"),
            ("layout_offset_y", 0, "Vertical offset adjustment.", "int"),
            ("layout_padding", 0, "Inner padding within the layout area.", "int"),
            ("layout_margin", 0, "Outer margin around the layout area.", "int"),
            ("layout_align", "center", "Horizontal alignment: left, center, right.", "string"),
            ("layout_valign", "middle", "Vertical alignment: top, middle, bottom.", "string"),
            ("layout_wrap", True, "Wrap text that exceeds layout width.", "bool"),
            ("layout_clip", False, "Clip/cut off text that exceeds bounds.", "bool"),
            ("layout_overflow", "visible", "Overflow handling: visible, hidden, scroll, auto.", "string"),
            ("layout_shrink", True, "Shrink layout to fit content (opposite of expand).", "bool"),
            ("layout_expand", False, "Expand layout to fill available space.", "bool"),
            ("layout_crop", False, "Crop output to layout boundaries.", "bool"),
            ("layout_trim", True, "Trim trailing whitespace from output lines.", "bool"),
            ("layout_pad", True, "Pad output to full layout width.", "bool"),
        ]),
        ("Color Settings", [
            ("color", "", "Default ASCII art foreground color override.", "string"),
            ("bg", "", "Default ASCII art background color.", "string"),
            ("fg", "", "Default ASCII art foreground color.", "string"),
            ("dim", "", "Dim/subdued color for secondary elements.", "string"),
            ("bright", "", "Bright/highlight color for prominent elements.", "string"),
            ("accent", "", "Accent color for emphasis and highlights.", "string"),
            ("highlight", "", "Highlight color for focused/selected elements.", "string"),
            ("header_color", "", "Header/title color within ASCII section.", "string"),
            ("header_bg", "", "Header background color within ASCII section.", "string"),
            ("title_color", "", "Title text color (overrides header_color).", "string"),
            ("title_bg", "", "Title background color.", "string"),
            ("border_color_ascii", "", "Border color for ASCII art section.", "string"),
            ("border_bg", "", "Border background color.", "string"),
            ("shadow_color", "", "Shadow/drop color for effects.", "string"),
            ("glow_color", "", "Glow/light color for glow effects.", "string"),
        ]),
        ("Text Content", [
            ("text", "Today", "Text content for the ASCII art banner.\nThis text is rendered using the selected font.", "string"),
            ("title_text", "", "Title text override (replaces text for title display).", "string"),
            ("subtitle_text", "", "Subtitle text shown below the main ASCII title.", "string"),
            ("header_text", "", "Header text displayed before the ASCII art.", "string"),
            ("footer_text", "", "Footer text displayed after the ASCII art.", "string"),
            ("caption_text", "", "Caption/label text for the ASCII section.", "string"),
            ("label_text", "", "Section label text (appears in the section header).", "string"),
        ]),
        ("Border Settings", [
            ("border", False, "Enable a border around the ASCII art.\nOverrides global border_style for ASCII section.", "bool"),
            ("border_style_ascii", "single", "ASCII art border style override.\nOptions: none, single, double, heavy, rounded, dotted, dashed, ascii.", "string"),
            ("border_color_ascii", "", "ASCII border color override.", "string"),
            ("border_width_ascii", 1, "ASCII border thickness (1-5 characters).", "int"),
            ("border_char_ascii", "", "Custom border character for ASCII section.", "string"),
            ("border_top", "", "Custom top border character.", "string"),
            ("border_bottom", "", "Custom bottom border character.", "string"),
            ("border_left", "", "Custom left border character.", "string"),
            ("border_right", "", "Custom right border character.", "string"),
            ("border_corner", "", "Custom corner character for borders.", "string"),
            ("border_radius", 0, "Corner radius (rounding) for border corners.\n0 = sharp corners, >0 = rounded.", "int"),
            ("border_collapse", False, "Collapse adjacent borders into single lines.", "bool"),
        ]),
        ("Metadata", [
            ("variant", "", "ASCII rendering variant/version name.", "string"),
            ("version", "", "ASCII renderer version identifier.", "string"),
            ("layer", 0, "Render layer/stacking order index.", "int"),
            ("priority", 0, "Render priority (higher = processed earlier).", "int"),
            ("weight", 0, "Render weight/emphasis level.", "int"),
        ]),
    ]

    for group_name, items in ascii_groups:
        parts.append(_subsection(group_name))
        for k, v, d, u in items:
            parts.append(_param(k, v, d, u))
            parts.append("")

    # ── [display.colors] section ──
    parts.append(_section("display.colors", [
        "Per-section color customization.",
        "",
        "Override colors for each major section independently.",
        "Colors can be: named (red, blue), hex (#ff0000),",
        "or RGB (rgb(255,0,0)). Leave empty for theme default.",
        "",
        "Sections: ascii, calendar, fortune, weather, header,",
        "footer, title, time, lunar, section, border, separator.",
    ]))
    parts.append("")
    parts.append("[display.colors]\n")

    color_sections = ["ascii", "calendar", "fortune", "weather", "header",
                      "footer", "title", "time", "lunar", "section", "border", "separator"]
    color_types = ["color", "bg", "fg", "accent", "highlight", "dim", "bright",
                    "header_color", "header_bg", "title_color", "title_bg",
                    "border_color", "separator_color", "divider_color",
                    "icon_color", "label_color", "value_color"]
    for sec in color_sections:
        for ct in color_types:
            parts.append(_param(f"{sec}_{ct}", "",
                f"Color override for {sec} section {ct}.\nLeave empty for automatic color based on theme.", "string"))
            parts.append("")

    # ── [weather] section (300+ lines) ──
    parts.append(_section("weather", [
        "Weather information settings.",
        "",
        "Controls weather data fetching, display, units, and alerts.",
        "Supports multiple weather data sources for global coverage.",
        "",
        "Data sources (auto-detects China IPs):",
        "- auto:           Auto-detect best source",
        "- uapis:          China-specific weather API (uapis.cn)",
        "- open-meteo:     Open-Meteo (global, free, no API key)",
        "- wttr:           wttr.in (global, curl-friendly)",
        "- openweather:    OpenWeatherMap (requires API key)",
        "- visual-crossing: Visual Crossing (requires API key)",
    ]))
    parts.append("")
    parts.append("[weather]\n")

    weather_items = [
        ("enabled", True, "Master switch for weather display.\nWhen disabled, weather section is hidden.", "bool"),
        ("default_city", "Beijing", "Default city name for weather queries.\n"
         "Overridden by --city CLI flag or per-request input.\n"
         "Use English or native names depending on the data source.", "string"),
        ("default_region", "", "Default region/state/province for weather queries.\n"
         "Helps disambiguate cities with the same name.", "string"),
        ("default_country", "", "Default ISO country code for weather queries.\n"
         "Example: 'CN' for China, 'US' for USA, 'JP' for Japan.", "string"),
        ("unit", "celsius", "Temperature display unit.\n"
         "- celsius:    Celsius / Centigrade (°C)\n"
         "- fahrenheit: Fahrenheit (°F)\n"
         "- kelvin:     Kelvin (K)", "string"),
        ("wind_unit", "kmh", "Wind speed display unit.\n"
         "- kmh:      Kilometers per hour (km/h)\n"
         "- mph:      Miles per hour (mph)\n"
         "- ms:       Meters per second (m/s)\n"
         "- knots:    Nautical miles per hour (kn)\n"
         "- beaufort: Beaufort scale (0-12)", "string"),
        ("pressure_unit", "hpa", "Atmospheric pressure unit.\n"
         "- hpa:   Hectopascals (hPa)\n"
         "- mbar:  Millibars (mb)\n"
         "- inhg:  Inches of mercury (inHg)\n"
         "- mmhg:  Millimeters of mercury (mmHg)\n"
         "- psi:   Pounds per square inch\n"
         "- atm:   Atmospheres", "string"),
        ("visibility_unit", "km", "Visibility distance unit.\n"
         "- km:    Kilometers\n"
         "- miles: Miles\n"
         "- meters:  Meters", "string"),
        ("precip_unit", "mm", "Precipitation amount unit.\n"
         "- mm:   Millimeters\n"
         "- inch: Inches", "string"),
        ("speed_unit", "kmh", "General speed unit for weather display.", "string"),
        ("temp_precision", 1, "Number of decimal places for temperature display.\n"
         "0 = integers only, 1 = one decimal, 2 = two decimals.", "int"),
        ("api_key", "", "Weather API key (for services that require one).\n"
         "Needed for: openweather, visual-crossing, accuweather.\n"
         "Keep this value private — do not share your API key.", "string"),
        ("source", "auto", "Weather data source selector.\n"
         "- auto:           Auto-detect (uapis for CN, open-meteo otherwise)\n"
         "- uapis:          China weather API (uapis.cn)\n"
         "- open-meteo:     Free global weather API (no key needed)\n"
         "- wttr:           wttr.in weather service\n"
         "- openweather:    OpenWeatherMap (requires api_key)\n"
         "- visual-crossing: Visual Crossing (requires api_key)", "string"),
        ("endpoint", "", "Custom API endpoint URL.\n"
         "Override the default API server for the selected source.\n"
         "Useful for proxied/mirrored API services.", "string"),
        ("forecast_days", 1, "Number of forecast days to display (0-7).\n"
         "0 = current conditions only (no forecast).\n"
         "1 = today only. 3 = 3-day forecast. 7 = weekly forecast.", "int"),
        ("forecast_hours", 0, "Hourly forecast hours (0-48).\n"
         "0 = no hourly forecast. 24 = full day. 48 = two days.", "int"),
        ("forecast_interval", 1, "Interval between hourly forecast entries.\n"
         "1 = every hour, 3 = every 3 hours, 6 = every 6 hours.", "int"),
        ("forecast_format", "table", "Forecast display format.\n"
         "- table:     Tabular display\n"
         "- list:      Compact list layout\n"
         "- json:      Raw JSON output\n"
         "- chart:     ASCII bar chart\n"
         "- sparkline: Inline sparkline chart\n"
         "- bar:       Horizontal bar chart\n"
         "- line:      Line chart (ASCII)", "string"),
        ("forecast_chart_width", 40, "Width of forecast charts in characters.", "int"),
        ("forecast_chart_style", "bar", "Chart visual style: bar, line, area, spark.", "string"),
        ("fetch_timeout", 10, "API fetch timeout in seconds.\n"
         "How long to wait before considering a request failed.", "int"),
        ("fetch_retry", 3, "Number of retry attempts on fetch failure.\n"
         "Total attempts = retry + 1 (initial).", "int"),
        ("fetch_delay", 0.5, "Initial delay between retries in seconds.\n"
         "Doubles with each subsequent retry (exponential backoff).", "float"),
        ("fetch_backoff", 2.0, "Retry backoff multiplier.\n"
         "Each retry waits: delay * backoff^retry_number.", "float"),
        ("fetch_max_retries", 5, "Maximum number of retry attempts.\n"
         "Hard limit regardless of retry setting.", "int"),
        ("fetch_interval", 300, "Minimum interval between API fetches in seconds.\n"
         "Prevents too-frequent requests (rate limiting).", "int"),
        ("fetch_cooldown", 60, "Cooldown after a failed fetch in seconds.\n"
         "Wait time before attempting another fetch after failure.", "int"),
        ("fetch_throttle", 0, "Throttle delay between multiple requests in ms.\n"
         "For batching multiple weather queries.", "int"),
        ("fetch_user_agent", "", "Custom HTTP User-Agent header.\n"
         "Some APIs require a specific user agent.\n"
         "Leave empty for default: 'Today CLI/1.0'.", "string"),
        # Show/hide toggles
        ("show_temp", True, "Show temperature value in weather display.", "bool"),
        ("show_humidity", True, "Show humidity percentage.", "bool"),
        ("show_wind", True, "Show wind speed and direction.", "bool"),
        ("show_pressure", True, "Show barometric pressure.", "bool"),
        ("show_visibility", True, "Show visibility distance.", "bool"),
        ("show_uv", True, "Show UV index rating.", "bool"),
        ("show_cloud", True, "Show cloud cover percentage.", "bool"),
        ("show_rain", True, "Show rain/precipitation amount.", "bool"),
        ("show_snow", True, "Show snowfall amount.", "bool"),
        ("show_feels_like", True, "Show 'feels-like' temperature (apparent temp).", "bool"),
        ("show_dew_point", True, "Show dew point temperature.", "bool"),
        ("show_heat_index", True, "Show heat index (when applicable).", "bool"),
        ("show_wind_chill", True, "Show wind chill factor (when applicable).", "bool"),
        ("show_sunrise", True, "Show sunrise time.", "bool"),
        ("show_sunset", True, "Show sunset time.", "bool"),
        ("show_moon_phase", True, "Show current moon phase.", "bool"),
        ("show_condition", True, "Show weather condition description (e.g. 'Sunny').", "bool"),
        ("show_icon_weather", True, "Show weather condition icon/emoji.", "bool"),
        ("show_description", True, "Show full weather description text.", "bool"),
        ("show_detail", True, "Show detailed weather information.", "bool"),
        ("show_extra", True, "Show extra/additional weather data.", "bool"),
        ("show_alerts", True, "Show weather alerts/warnings.", "bool"),
        ("show_advisories", True, "Show weather advisories (less severe than warnings).", "bool"),
        ("show_aqi", True, "Show Air Quality Index (AQI) data.", "bool"),
        ("show_location", True, "Show location name in weather header.", "bool"),
        ("show_city_name", True, "Show city name in weather display.", "bool"),
        ("show_region_name", True, "Show region/state name.", "bool"),
        ("show_country_name", True, "Show country name.", "bool"),
        ("show_time_weather", True, "Show weather data timestamp.", "bool"),
        ("show_timestamp", True, "Show update/fetch timestamp.", "bool"),
        ("show_source_credit", True, "Show data source attribution/credit.", "bool"),
        ("show_update_time", True, "Show last update time.", "bool"),
        ("show_header_weather", True, "Show weather section header.", "bool"),
        ("show_separator_weather", True, "Show weather section separators.", "bool"),
        ("show_min", True, "Show minimum temperature.", "bool"),
        ("show_max", True, "Show maximum temperature.", "bool"),
        ("show_high", True, "Show high temperature for the period.", "bool"),
        ("show_low", True, "Show low temperature for the period.", "bool"),
        ("show_average", True, "Show average temperature.", "bool"),
        ("show_morning", True, "Show morning forecast data.", "bool"),
        ("show_afternoon", True, "Show afternoon forecast data.", "bool"),
        ("show_evening", True, "Show evening/night forecast data.", "bool"),
        ("show_night", True, "Show late night forecast data.", "bool"),
        ("show_today", True, "Show today's forecast.", "bool"),
        ("show_tomorrow", True, "Show tomorrow's forecast.", "bool"),
        ("show_hourly", True, "Show hourly forecast breakdown.", "bool"),
        ("show_daily", True, "Show daily forecast summary.", "bool"),
        ("show_weekly", True, "Show weekly forecast overview.", "bool"),
        ("show_summary", True, "Show weather summary line.", "bool"),
        ("show_overview", True, "Show weather overview section.", "bool"),
        ("show_extended", False, "Show extended/advanced forecast data.", "bool"),
        # Hide toggles
        ("hide_temp", False, "Explicitly hide temperature.", "bool"),
        ("hide_humidity", False, "Explicitly hide humidity.", "bool"),
        ("hide_wind", False, "Explicitly hide wind data.", "bool"),
        ("hide_pressure", False, "Explicitly hide pressure.", "bool"),
        ("hide_visibility", False, "Explicitly hide visibility.", "bool"),
        ("hide_uv", False, "Explicitly hide UV index.", "bool"),
        ("hide_alerts", False, "Explicitly hide weather alerts.", "bool"),
        ("hide_aqi", False, "Explicitly hide AQI data.", "bool"),
        ("hide_feels_like", False, "Explicitly hide feels-like temperature.", "bool"),
        ("hide_sunrise", False, "Explicitly hide sunrise time.", "bool"),
        ("hide_sunset", False, "Explicitly hide sunset time.", "bool"),
        ("hide_moon", False, "Explicitly hide moon phase.", "bool"),
        ("hide_condition", False, "Explicitly hide weather condition.", "bool"),
        ("hide_description", False, "Explicitly hide weather description.", "bool"),
        ("hide_detail", False, "Explicitly hide weather details.", "bool"),
        ("hide_icon", False, "Explicitly hide weather icon.", "bool"),
        ("hide_source", False, "Explicitly hide data source credit.", "bool"),
        ("hide_header", False, "Explicitly hide weather section header.", "bool"),
        ("hide_separator", False, "Explicitly hide section separators.", "bool"),
        ("hide_location", False, "Explicitly hide location info.", "bool"),
        ("hide_city", False, "Explicitly hide city name.", "bool"),
        ("hide_region", False, "Explicitly hide region name.", "bool"),
        ("hide_country", False, "Explicitly hide country name.", "bool"),
        ("hide_update_time", False, "Explicitly hide update timestamp.", "bool"),
        ("hide_forecast", False, "Explicitly hide forecast data.", "bool"),
        ("hide_hourly", False, "Explicitly hide hourly forecast.", "bool"),
        ("hide_daily", False, "Explicitly hide daily forecast.", "bool"),
        ("hide_weekly", False, "Explicitly hide weekly forecast.", "bool"),
        ("hide_min", False, "Explicitly hide minimum temperature.", "bool"),
        ("hide_max", False, "Explicitly hide maximum temperature.", "bool"),
        ("hide_high_low", False, "Explicitly hide high/low temperature.", "bool"),
        ("hide_morning", False, "Explicitly hide morning data.", "bool"),
        ("hide_afternoon", False, "Explicitly hide afternoon data.", "bool"),
        ("hide_evening", False, "Explicitly hide evening data.", "bool"),
        ("hide_night", False, "Explicitly hide nighttime data.", "bool"),
        ("hide_today", False, "Explicitly hide today's data.", "bool"),
        ("hide_tomorrow", False, "Explicitly hide tomorrow's data.", "bool"),
        ("hide_summary", False, "Explicitly hide weather summary.", "bool"),
        ("hide_overview", False, "Explicitly hide weather overview.", "bool"),
        ("hide_extended", False, "Explicitly hide extended forecast.", "bool"),
        ("hide_pm25", False, "Explicitly hide PM2.5 data.", "bool"),
        ("hide_pm10", False, "Explicitly hide PM10 data.", "bool"),
        ("hide_o3", False, "Explicitly hide Ozone data.", "bool"),
        ("hide_no2", False, "Explicitly hide NO2 data.", "bool"),
        ("hide_so2", False, "Explicitly hide SO2 data.", "bool"),
        ("hide_co", False, "Explicitly hide CO data.", "bool"),
        # AQI
        ("aqi_enabled", True, "Enable AQI (Air Quality Index) display.", "bool"),
        ("aqi_style", "colorful", "AQI display visual style.\n"
         "- colorful:  Color-coded by AQI level\n"
         "- simple:    Minimal AQI text\n"
         "- minimal:   Just the AQI number\n"
         "- numeric:   Numeric value with label\n"
         "- detailed:  Full breakdown by pollutant", "string"),
        ("aqi_format", "full", "AQI data format level.\n"
         "- full:   Complete AQI info with all pollutants\n"
         "- short:  Brief AQI summary\n"
         "- numeric: Numeric value only", "string"),
        ("aqi_detail", "normal", "AQI detail level.\n"
         "- brief:  Quick AQI overview\n"
         "- normal: Standard AQI details\n"
         "- full:   Comprehensive AQI data", "string"),
        ("aqi_threshold", 50, "AQI alert threshold value.\n"
         "When AQI exceeds this, display an alert/warning.\n"
         "Based on the selected AQI scale (CN=50, US=50).", "int"),
        ("aqi_color", "", "AQI display color override.\n"
         "Leave empty for standard AQI color coding (green-yellow-red-purple).", "string"),
        ("aqi_icon", "", "AQI status icon override.\n"
         "Leave empty for default AQI icons.", "string"),
        ("aqi_label", "", "AQI level label override.\n"
         "Leave empty for default labels (Good, Moderate, etc.).", "string"),
        ("aqi_scale", "cn", "AQI scale/standard to use.\n"
         "- cn: China MEP scale (0-500)\n"
         "- us: US EPA scale (0-500)\n"
         "- uk: UK DAQI scale (1-10)\n"
         "- eu: EU EEA scale (0-500)\n"
         "- in: India CPCB scale (0-500)", "string"),
        ("aqi_standard", "cn", "AQI evaluation standard name.", "string"),
        ("aqi_source", "auto", "AQI data source.\n"
         "- auto:     Auto-detect from weather source\n"
         "- waqi:     World Air Quality Index\n"
         "- openaq:   OpenAQ platform\n"
         "- custom:   Custom AQI endpoint", "string"),
        ("aqi_pollutant", "", "Primary pollutant to highlight.\n"
         "Options: pm25, pm10, o3, no2, so2, co.\n"
         "Leave empty to auto-detect the worst pollutant.", "string"),
        ("aqi_show_pm25", True, "Show PM2.5 (fine particulate matter) level.", "bool"),
        ("aqi_show_pm10", True, "Show PM10 (coarse particulate matter) level.", "bool"),
        ("aqi_show_o3", True, "Show Ozone (O3) concentration.", "bool"),
        ("aqi_show_no2", True, "Show Nitrogen Dioxide (NO2) concentration.", "bool"),
        ("aqi_show_so2", True, "Show Sulfur Dioxide (SO2) concentration.", "bool"),
        ("aqi_show_co", True, "Show Carbon Monoxide (CO) concentration.", "bool"),
        # Alerts
        ("alert_enabled", True, "Enable weather alert/warning display.", "bool"),
        ("alert_style", "detailed", "Alert display style.\n"
         "- brief:   Short alert summary only\n"
         "- normal:  Standard alert with title and severity\n"
         "- detailed: Full alert with description and advice\n"
         "- full:    Complete alert details", "string"),
        ("alert_level", "all", "Alert severity level to show.\n"
         "- all:      Show all alerts\n"
         "- warning:  Warnings only\n"
         "- watch:    Watches only\n"
         "- advisory: Advisories only", "string"),
        ("alert_severity", "all", "Minimum alert severity to display.\n"
         "- extreme:  Only extreme alerts\n"
         "- severe:   Severe and above\n"
         "- moderate: Moderate and above\n"
         "- minor:    Minor and above\n"
         "- all:      All severities", "string"),
        ("alert_color", "red", "Alert text color override.\n"
         "Color for alert/warning text in the display.", "string"),
        ("alert_format", "full", "Alert message format.\n"
         "- full:  Complete alert with all fields\n"
         "- short: Condensed alert format\n"
         "- brief: One-line alert summary", "string"),
        ("alert_max_count", 5, "Maximum number of alerts to display at once.\n"
         "Prevents alert overflow in the display.", "int"),
        ("alert_min_severity", "minor", "Minimum severity threshold for display.\n"
         "Alerts below this severity are hidden.", "string"),
        ("alert_region", "", "Filter alerts by region/location.\n"
         "Leave empty to show all alerts for the current location.", "string"),
        ("alert_source", "auto", "Alert data source.\n"
         "- auto:   Auto-detect best alert source\n"
         "- uapis:  China alerts (from uapis.cn)\n"
         "- custom: Custom alert endpoint", "string"),
        # Layout
        ("layout_weather", "vertical", "Weather data layout.\n"
         "- vertical:   Top-to-bottom, one field per line\n"
         "- horizontal: Side-by-side fields\n"
         "- grid:       Two-column grid layout\n"
         "- compact:    Single-line compact layout", "string"),
        ("template_weather", "default", "Weather display template name.\n"
         "Custom templates can be created as plugins.", "string"),
        ("format_weather", "default", "Weather output format override.", "string"),
        ("width_weather", 0, "Weather section width (0 = use global width).", "int"),
        ("compact_weather", False, "Compact weather display mode.", "bool"),
        ("detailed_weather", False, "Detailed weather display mode.", "bool"),
        ("minimal_weather", False, "Minimal weather display (just temperature + condition).", "bool"),
        ("full_weather", False, "Full/extended weather display.", "bool"),
        ("color_weather", "", "Weather section color override.", "string"),
        ("theme_weather", "default", "Weather display theme name.", "string"),
        ("order_weather", "default", "Weather fields display order.\n"
         "Comma-separated field names in desired order.", "string"),
        ("wind_direction_display", "arrow",
         "Wind direction display style.\n"
         "- arrow:  Unicode arrow characters (↑↓←→)\n"
         "- text:   Cardinal text (N, S, E, W)\n"
         "- degree: Degrees (0-360)\n"
         "- both:   Both arrow and text", "string"),
        ("wind_speed_display", "numeric",
         "Wind speed display style.\n"
         "- numeric:  Number with unit\n"
         "- bar:      Horizontal bar indicator\n"
         "- gauge:    ASCII gauge indicator\n"
         "- text:     Descriptive text (calm, breezy, etc.)", "string"),
        ("wind_icon", True, "Show wind icon.", "bool"),
        ("humidity_icon", True, "Show humidity icon.", "bool"),
        ("pressure_icon", True, "Show pressure icon.", "bool"),
        ("visibility_icon", True, "Show visibility icon.", "bool"),
        ("uv_icon", True, "Show UV index icon.", "bool"),
        ("sunrise_icon", True, "Show sunrise icon.", "bool"),
        ("sunset_icon", True, "Show sunset icon.", "bool"),
        ("moon_icon", True, "Show moon phase icon.", "bool"),
        ("aqi_icon_weather", True, "Show AQI icon.", "bool"),
        ("alert_icon", True, "Show alert/warning icon.", "bool"),
        ("location_icon", True, "Show location icon.", "bool"),
        ("temp_icon", True, "Show temperature icon.", "bool"),
        ("feels_like_icon", True, "Show feels-like icon.", "bool"),
        ("dew_point_icon", True, "Show dew point icon.", "bool"),
        ("cloud_icon", True, "Show cloud cover icon.", "bool"),
        ("rain_icon", True, "Show rain icon.", "bool"),
        ("snow_icon", True, "Show snow icon.", "bool"),
        ("precip_icon", True, "Show precipitation icon.", "bool"),
        ("condition_icon", True, "Show condition description icon.", "bool"),
        ("label_temp", "", "Custom temperature label text.", "string"),
        ("label_humidity", "", "Custom humidity label text.", "string"),
        ("label_wind", "", "Custom wind label text.", "string"),
        ("label_pressure", "", "Custom pressure label text.", "string"),
        ("label_visibility", "", "Custom visibility label text.", "string"),
        ("label_uv", "", "Custom UV index label text.", "string"),
        ("label_feels_like", "", "Custom feels-like label text.", "string"),
        ("label_dew_point", "", "Custom dew point label text.", "string"),
        ("label_cloud", "", "Custom cloud cover label text.", "string"),
        ("label_rain", "", "Custom rain label text.", "string"),
        ("label_snow", "", "Custom snow label text.", "string"),
        ("label_precip", "", "Custom precipitation label text.", "string"),
        ("label_sunrise", "", "Custom sunrise label text.", "string"),
        ("label_sunset", "", "Custom sunset label text.", "string"),
        ("label_moon", "", "Custom moon phase label text.", "string"),
        ("label_aqi", "", "Custom AQI label text.", "string"),
        ("label_alert", "", "Custom alert label text.", "string"),
        ("label_condition", "", "Custom condition label text.", "string"),
        ("label_location", "", "Custom location label text.", "string"),
        ("label_city", "", "Custom city name label.", "string"),
        ("label_region_weather", "", "Custom region label.", "string"),
        ("label_country_weather", "", "Custom country label.", "string"),
        ("label_forecast", "", "Custom forecast label.", "string"),
        ("label_today_weather", "", "Custom today label.", "string"),
        ("label_tomorrow_weather", "", "Custom tomorrow label.", "string"),
        ("label_update", "", "Custom update time label.", "string"),
        ("label_source", "", "Custom data source label.", "string"),
        ("weather_separator_char", "─", "Weather section separator character.", "string"),
        ("weather_separator_color", "", "Weather section separator color.", "string"),
        ("weather_padding", 0, "Weather section inner padding.", "int"),
        ("weather_margin", 0, "Weather section outer margin.", "int"),
        ("weather_border", False, "Show border around weather section.", "bool"),
        ("weather_border_style", "", "Weather section border style.", "string"),
        ("weather_border_color", "", "Weather section border color.", "string"),
        ("weather_compact_fields", False, "Compact field layout (label: value on same line).", "bool"),
        ("weather_field_separator", " • ", "Separator between compact fields.", "string"),
        ("weather_line_spacing", 0, "Extra spacing between weather data lines.", "int"),
        ("weather_indent", 2, "Weather content indentation.", "int"),
    ]
    for k, v, d, u in weather_items:
        parts.append(_param(k, v, d, u))
        parts.append("")

    # ── [fortune] section (100+ lines) ──
    parts.append(_section("fortune", [
        "Fortune / daily horoscope settings.",
        "",
        "Controls fortune-telling algorithm, zodiac signs, affirmations,",
        "lucky numbers/colors, and daily advice generation.",
        "",
        "Available algorithms: classical, modern, hybrid, tarot, iching,",
        "astrology, numerology, bazi, ziwei.",
    ]))
    parts.append("")
    parts.append("[fortune]\n")

    fortune_items = [
        ("enabled", True, "Enable fortune/horoscope display.", "bool"),
        ("algorithm", "classical",
         "Fortune calculation algorithm.\n"
         "- classical: Traditional Chinese fortune (五行八字)\n"
         "- modern:    Modern psychological approach\n"
         "- hybrid:    Combined classical and modern\n"
         "- tarot:     Tarot card-based fortune\n"
         "- iching:    I Ching (Book of Changes) hexagrams\n"
         "- astrology: Western astrology influence\n"
         "- numerology:Numerology (number-based)\n"
         "- bazi:      Chinese Four Pillars of Destiny\n"
         "- ziwei:     Purple Star Astrology (紫微斗数)", "string"),
        ("detail_level", "normal", "Fortune detail level.\n"
         "- brief:         Short summary\n"
         "- normal:        Standard detail\n"
         "- full:          Detailed reading\n"
         "- comprehensive: Full comprehensive analysis", "string"),
        ("show_zodiac", True, "Show zodiac sign information.", "bool"),
        ("show_western", True, "Show Western zodiac sign.", "bool"),
        ("show_chinese", True, "Show Chinese zodiac animal sign.", "bool"),
        ("zodiac_type", "both", "Zodiac display type.\n"
         "- both:    Show both Western and Chinese zodiac\n"
         "- western: Show Western zodiac only\n"
         "- chinese: Show Chinese zodiac only", "string"),
        ("zodiac_style", "", "Zodiac sign display style.", "string"),
        ("zodiac_color", "", "Zodiac text color override.", "string"),
        ("zodiac_format", "full", "Zodiac display format.\n"
         "- short:    Brief zodiac name\n"
         "- full:     Full zodiac with symbol\n"
         "- symbolic: Just the zodiac symbol", "string"),
        ("zodiac_symbol", True, "Show zodiac symbol/glyph alongside the name.", "bool"),
        ("zodiac_animal", True, "Show Chinese zodiac animal name.", "bool"),
        ("zodiac_element", True, "Show zodiac associated element.", "bool"),
        ("show_advice", True, "Show daily advice/guidance.\n"
         "Advice is algorithm-generated based on fortune level.", "bool"),
        ("advice_style", "", "Advice display visual style.", "string"),
        ("advice_color", "", "Advice text color override.", "string"),
        ("advice_count", 3, "Number of advice items to display.\n"
         "Range: 1-10. More advice items provide broader guidance.", "int"),
        ("advice_source", "auto", "Advice generation source.\n"
         "- auto:         Auto-select based on algorithm\n"
         "- classical:    Classical wisdom sayings\n"
         "- modern:       Modern psychological advice\n"
         "- wisdom:       General wisdom quotes\n"
         "- quotes:       Famous/inspirational quotes\n"
         "- affirmations: Positive affirmations\n"
         "- custom:       Custom advice from plugin", "string"),
        ("show_affirmation", False, "Show a daily positive affirmation.", "bool"),
        ("affirmation_style", "", "Affirmation text display style.", "string"),
        ("affirmation_color", "", "Affirmation text color override.", "string"),
        ("affirmation_count", 1, "Number of daily affirmations to display.", "int"),
        ("affirmation_set", "general",
         "Affirmation category/theme set.\n"
         "- general:     General positive affirmations\n"
         "- success:     Success and achievement\n"
         "- health:      Health and wellness\n"
         "- love:        Love and relationships\n"
         "- wealth:      Wealth and prosperity\n"
         "- wisdom:      Wisdom and knowledge\n"
         "- peace:       Inner peace and calm\n"
         "- strength:    Strength and resilience\n"
         "- growth:      Personal growth\n"
         "- gratitude:   Gratitude and appreciation\n"
         "- mindfulness: Mindfulness and presence\n"
         "- courage:     Courage and bravery\n"
         "- creativity:  Creativity and inspiration\n"
         "- happiness:   Joy and happiness\n"
         "- balance:     Life balance and harmony\n"
         "- purpose:     Life purpose and meaning\n"
         "- abundance:   Abundance and plenty\n"
         "- joy:         Simple joys\n"
         "- hope:        Hope and optimism\n"
         "- faith:       Faith and trust\n"
         "- inspiration: Inspiration and motivation\n"
         "- motivation:  Action and motivation\n"
         "- positivity:  Positive thinking\n"
         "- confidence:  Self-confidence\n"
         "- energy:      Vitality and energy\n"
         "- calm:        Calm and serenity\n"
         "- clarity:     Clarity and focus\n"
         "- focus:       Concentration and focus\n"
         "- harmony:     Balance and harmony\n"
         "- resilience:  Bounce back ability", "string"),
        ("show_lucky_numbers", True, "Show lucky numbers for the day.", "bool"),
        ("show_lucky_color", True, "Show lucky color for the day.", "bool"),
        ("show_lucky_direction", True, "Show lucky direction for the day.", "bool"),
        ("show_lucky_element", True, "Show lucky element for the day.\n"
         "Based on Chinese Five Elements (Wu Xing).", "bool"),
        ("lucky_style", "", "Lucky information display style.", "string"),
        ("lucky_format", "full", "Lucky info format.\n"
         "- full:  Complete lucky info with labels\n"
         "- brief: Compact lucky info", "string"),
        ("fortune_color", "", "Fortune text color override.", "string"),
        ("fortune_theme", "", "Fortune section color theme.", "string"),
        ("fortune_style", "", "Fortune display visual style.", "string"),
        ("fortune_format", "normal", "Fortune text format.\n"
         "- normal: Standard format\n"
         "- poetic: Poetic/lyrical format\n"
         "- direct: Direct, plain language", "string"),
        ("fortune_layout", "vertical", "Fortune data layout.\n"
         "- vertical:   Stacked vertically\n"
         "- horizontal: Side by side", "string"),
        ("fortune_icon", "", "Fortune section icon override.", "string"),
        ("fortune_header", "", "Custom fortune section header text.", "string"),
        ("fortune_footer", "", "Custom fortune section footer text.", "string"),
        ("fortune_section_spacing", 0, "Extra spacing within fortune section.", "int"),
        ("show_fortune_icon", True, "Show fortune level icon.", "bool"),
        ("show_fortune_level", True, "Show fortune level text.", "bool"),
        ("show_fortune_date", True, "Show fortune date info.", "bool"),
        ("show_fortune_algorithm", True, "Show algorithm name used.", "bool"),
        ("show_fortune_header", True, "Show fortune section header.", "bool"),
        ("fortune_border", False, "Show border around fortune section.", "bool"),
        ("fortune_border_style", "", "Fortune section border style.", "string"),
        ("fortune_border_color", "", "Fortune section border color.", "string"),
        ("fortune_margin", 0, "Fortune section outer margin.", "int"),
        ("fortune_padding", 0, "Fortune section inner padding.", "int"),
        ("fortune_width", 0, "Fortune section width override.", "int"),
        ("fortune_align_sec", "", "Fortune section horizontal alignment.", "string"),
        ("show_element", True, "Show Five Elements association.", "bool"),
        ("show_animal", True, "Show Chinese zodiac animal.", "bool"),
        ("show_stem_branch", True, "Show Heavenly Stem and Earthly Branch.", "bool"),
        ("show_five_phases", True, "Show Five Phase cycle relationship.", "bool"),
        ("show_yin_yang", True, "Show Yin/Yang balance indicator.", "bool"),
        ("advice_randomize", False, "Randomize advice selection order.", "bool"),
        ("advice_max_length", 200, "Maximum advice text length in chars.", "int"),
        ("advice_show_source", False, "Show advice source/origin.", "bool"),
        ("affirmation_header", "", "Custom affirmation section header.", "string"),
        ("affirmation_footer", "", "Custom affirmation section footer.", "string"),
        ("affirmation_width", 0, "Affirmation text width (0 = auto).", "int"),
        ("affirmation_align_sec", "center", "Affirmation text alignment.", "string"),
        ("lucky_number_count", 3, "Number of lucky numbers to show.", "int"),
        ("lucky_number_min", 1, "Minimum lucky number value.", "int"),
        ("lucky_number_max", 99, "Maximum lucky number value.", "int"),
        ("lucky_color_format", "name", "Lucky color format: name, hex, rgb.", "string"),
        ("zodiac_sign_style", "full", "Zodiac sign display: short, full, symbol.", "string"),
        ("zodiac_emoji", True, "Show zodiac emoji symbol.", "bool"),
        ("zodiac_date_range", False, "Show zodiac date range.", "bool"),
        ("zodiac_house", False, "Show zodiac house/planet.", "bool"),
        ("zodiac_quality", False, "Show zodiac quality (cardinal, fixed, mutable).", "bool"),
        ("zodiac_ruling_planet", False, "Show zodiac ruling planet.", "bool"),
        ("zodiac_body_part", False, "Show zodiac associated body part.", "bool"),
        ("zodiac_tarot_card", False, "Show associated tarot card.", "bool"),
        ("zodiac_stone", False, "Show zodiac birthstone.", "bool"),
        ("zodiac_flower", False, "Show zodiac birth flower.", "bool"),
        ("zodiac_color_assoc", False, "Show zodiac associated color.", "bool"),
        ("zodiac_day", False, "Show zodiac associated day of week.", "bool"),
        ("zodiac_number", False, "Show zodiac associated number.", "bool"),
        ("zodiac_glyph", True, "Show zodiac glyph/symbol character.", "bool"),
        ("zodiac_house_system", "placidus", "House system: placidus, equal, whole, koch, porphyry.", "string"),
        ("zodiac_aspects", False, "Show planetary aspects.", "bool"),
        ("zodiac_aspect_orbs", 8, "Aspect orb tolerance in degrees.", "int"),
        ("zodiac_show_rising", False, "Show rising/ascendant sign.", "bool"),
        ("zodiac_show_moon_sign", False, "Show moon sign.", "bool"),
        ("zodiac_show_mercury", False, "Show Mercury sign.", "bool"),
        ("zodiac_show_venus", False, "Show Venus sign.", "bool"),
        ("zodiac_show_mars", False, "Show Mars sign.", "bool"),
        ("zodiac_show_jupiter", False, "Show Jupiter sign.", "bool"),
        ("zodiac_show_saturn", False, "Show Saturn sign.", "bool"),
        ("zodiac_show_uranus", False, "Show Uranus sign.", "bool"),
        ("zodiac_show_neptune", False, "Show Neptune sign.", "bool"),
        ("zodiac_show_pluto", False, "Show Pluto sign.", "bool"),
        ("zodiac_show_chiron", False, "Show Chiron sign.", "bool"),
        ("zodiac_show_lilith", False, "Show Black Moon Lilith sign.", "bool"),
        ("zodiac_show_north_node", False, "Show North Node sign.", "bool"),
        ("zodiac_show_south_node", False, "Show South Node sign.", "bool"),
        ("zodiac_show_fortune_pt", False, "Show Part of Fortune.", "bool"),
        ("zodiac_show_vertex", False, "Show Vertex point.", "bool"),
        ("zodiac_chart_style", "list", "Zodiac chart display: list, table, grid, wheel.", "string"),
        ("zodiac_chart_width", 0, "Zodiac chart width in chars.", "int"),
    ]
    for k, v, d, u in fortune_items:
        parts.append(_param(k, v, d, u))
        parts.append("")

    # ── [calendar] section (200+ lines) ──
    parts.append(_section("calendar", [
        "Calendar display settings.",
        "",
        "Controls the calendar grid layout, lunar dates, week start day,",
        "date highlighting, time display, and cell formatting.",
        "",
        "Supports multiple calendar systems and display styles.",
    ]))
    parts.append("")
    parts.append("[calendar]\n")

    calendar_items = [
        ("enabled_cal", True, "Enable calendar section display.", "bool"),
        ("year", 0, "Calendar year to display (0 = current year).", "int"),
        ("month", 0, "Calendar month to display (0 = current month, 1-12).", "int"),
        ("day", 0, "Calendar day to highlight (0 = today).", "int"),
        ("week_start", "monday", "First day of the week.\n"
         "- monday:  Monday start (ISO 8601)\n"
         "- sunday:  Sunday start (US/UK)\n"
         "- saturday: Saturday start (Middle East)", "string"),
        ("style_cal", "default", "Calendar visual style name.", "string"),
        ("layout_cal", "default", "Calendar layout arrangement.\n"
         "- default: Standard grid layout\n"
         "- compact: Tight/cramped grid\n"
         "- minimal: Minimal spacing layout\n"
         "- detailed: Detailed with info lines", "string"),
        ("template_cal", "", "Calendar display template.", "string"),
        ("format_cal", "default", "Calendar output format.", "string"),
        ("variant_cal", "default", "Calendar visual variant.", "string"),
        ("mode_cal", "month", "Calendar display mode.\n"
         "- month: Monthly grid view\n"
         "- year:  Full year overview\n"
         "- week:  Weekly view\n"
         "- day:   Single day view", "string"),
        ("border_style_cal", "", "Calendar border style override.", "string"),
        ("border_color_cal", "", "Calendar border color override.", "string"),
        ("border_width_cal", 1, "Calendar border thickness.", "int"),
        ("padding_cal", 0, "Calendar cell inner padding.", "int"),
        ("spacing_cal", 1, "Calendar element spacing.", "int"),
        ("width_cal", 0, "Calendar section width (0 = global).", "int"),
        ("compact_cal", False, "Compact calendar grid mode.\n"
         "Reduces cell sizes and spacing.", "bool"),
        ("minimal_cal", False, "Minimal calendar display.\n"
         "Only shows essential calendar elements.", "bool"),
        ("detailed_cal", False, "Detailed calendar with extra info.", "bool"),
        ("full_cal", False, "Full-featured calendar display.", "bool"),
        ("color_cal", "", "Calendar text color override.", "string"),
        ("theme_cal", "", "Calendar theme name.", "string"),
        ("align_cal", "center", "Calendar alignment within section.", "string"),
        # Cells
        ("cell_width", 3, "Calendar cell width in characters.\n"
         "Wider cells accommodate longer day numbers.", "int"),
        ("cell_height", 1, "Calendar cell height in lines.\n"
         "1 = single-line cells. 2+ = multi-line cells.", "int"),
        ("cell_padding", 0, "Cell inner padding (left/right).", "int"),
        ("cell_spacing", 0, "Space between adjacent cells.", "int"),
        ("cell_margin", 0, "Cell outer margin.", "int"),
        ("cell_gap", 0, "Extra gap between day cells.", "int"),
        ("cell_border", False, "Show borders around individual cells.", "bool"),
        ("cell_border_style", "", "Cell border style override.", "string"),
        ("cell_border_color", "", "Cell border color override.", "string"),
        ("cell_radius", 0, "Cell corner radius (rounded corners).", "int"),
        ("cell_color", "", "Cell text color.", "string"),
        ("cell_bg", "", "Cell background color.", "string"),
        ("cell_style", "", "Cell content style.", "string"),
        ("cell_format", "", "Cell content format string.", "string"),
        ("cell_align", "center", "Cell content horizontal alignment.", "string"),
        ("cell_valign", "middle", "Cell content vertical alignment.", "string"),
        ("cell_truncate", True, "Truncate content that exceeds cell width.", "bool"),
        ("cell_wrap", False, "Wrap content to multiple lines in cell.", "bool"),
        # Days
        ("day_color", "", "Day number text color.", "string"),
        ("day_bg", "", "Day number background color.", "string"),
        ("day_style", "", "Day number style.", "string"),
        ("day_format", "", "Day number format string.", "string"),
        ("day_prefix", "", "Prefix string before day numbers.", "string"),
        ("day_suffix", "", "Suffix string after day numbers.", "string"),
        ("day_width", 2, "Day number field width in characters.", "int"),
        ("day_align", "right", "Day number alignment within cell.\n"
         "- right:  Right-aligned (good for numbers)\n"
         "- left:   Left-aligned\n"
         "- center: Centered", "string"),
        ("day_pad", " ", "Day number padding character (typically space).", "string"),
        ("day_font", "", "Day number font override.", "string"),
        ("day_weight", "", "Day number font weight.", "string"),
        ("day_decorate", "", "Day number decoration style.", "string"),
        ("day_case", "", "Day text case: upper, lower, title.", "string"),
        ("day_transform", "", "Day number transform function.", "string"),
        # Highlights
        ("highlight_today", True, "Highlight today's date with special color.", "bool"),
        ("highlight_weekend", True, "Highlight Saturday and Sunday.", "bool"),
        ("highlight_holiday", True, "Highlight known holidays/special dates.", "bool"),
        ("highlight_event", True, "Highlight marked events on the calendar.", "bool"),
        ("highlight_special", True, "Highlight special/notable dates.", "bool"),
        ("highlight_sunday", True, "Highlight Sunday column.", "bool"),
        ("highlight_saturday", True, "Highlight Saturday column.", "bool"),
        ("highlight_weekday", False, "Highlight weekday columns.", "bool"),
        ("highlight_first_day", True, "Highlight the first day of the month.", "bool"),
        ("highlight_last_day", True, "Highlight the last day of the month.", "bool"),
        ("highlight_selected", False, "Highlight user-selected dates.", "bool"),
        ("highlight_range", False, "Highlight a date range.", "bool"),
        ("highlight_current", True, "Highlight the current day/week/month.", "bool"),
        ("highlight_past", False, "Highlight past dates (different style).", "bool"),
        ("highlight_future", False, "Highlight future dates (different style).", "bool"),
        ("highlight_adjacent", False, "Highlight adjacent month days shown in grid.", "bool"),
        ("highlight_other_month", True, "Highlight days from other months in the grid.", "bool"),
        ("highlight_empty", False, "Highlight empty/blank cells.", "bool"),
        ("weekend_color", "", "Weekend day text color.", "string"),
        ("weekend_bg", "", "Weekend cell background color.", "string"),
        ("weekend_style", "", "Weekend day style.", "string"),
        ("holiday_color", "", "Holiday text color.", "string"),
        ("holiday_bg", "", "Holiday background color.", "string"),
        ("holiday_style", "", "Holiday display style.", "string"),
        ("today_color", "", "Today's date text color.", "string"),
        ("today_bg", "", "Today's date background color.", "string"),
        ("today_style", "", "Today's date emphasis style.", "string"),
        ("event_color", "", "Event date text color.", "string"),
        ("event_bg", "", "Event date background color.", "string"),
        ("event_style", "", "Event display style.", "string"),
        ("special_color", "", "Special date text color.", "string"),
        ("special_bg", "", "Special date background color.", "string"),
        ("special_style", "", "Special date style.", "string"),
        # Weeks
        ("week_numbers", False, "Show week numbers in the calendar grid.", "bool"),
        ("week_number_style_cal", "simple", "Week number display style.\n"
         "- simple:    Just the number\n"
         "- bracketed: Number in brackets [1]\n"
         "- detailed:  'W1', 'W2', etc.\n"
         "- full:      Full 'Week 1' format", "string"),
        ("week_number_color", "", "Week number text color.", "string"),
        ("week_number_bg", "", "Week number background color.", "string"),
        ("week_number_format", "W{num}", "Week number format template.\n"
         "Use {num} as placeholder for the week number.", "string"),
        ("week_number_align", "center", "Week number alignment in its column.", "string"),
        ("week_number_width", 3, "Week number column width.", "int"),
        ("week_header", True, "Show weekday name header row.", "bool"),
        ("week_header_style", "", "Week header row style.", "string"),
        ("week_header_color", "", "Week header text color.", "string"),
        ("week_header_bg", "", "Week header background color.", "string"),
        ("week_header_format", "short", "Weekday name format.\n"
         "- min:   Minimum (M, T, W, T, F, S, S)\n"
         "- short: Short (Mo, Tu, We, Th, Fr, Sa, Su)\n"
         "- long:  Full (Monday, Tuesday, ...)", "string"),
        ("week_header_align", "center", "Week header alignment within cells.", "string"),
        ("week_separator", True, "Show separator between week rows.", "bool"),
        ("week_separator_style", "", "Week separator style.", "string"),
        ("week_separator_color", "", "Week separator color.", "string"),
        # Time
        ("time_enabled", True, "Show current time line in calendar header.", "bool"),
        ("time_style_cal", "normal", "Time display style.\n"
         "- normal:  Standard HH:MM:SS format\n"
         "- short:   HH:MM format\n"
         "- digital: Digital clock style\n"
         "- analog:  Analog/ASCII clock", "string"),
        ("time_color_cal", "", "Time display text color.", "string"),
        ("time_format_cal", "24h", "Time format: 12h or 24h.", "string"),
        ("time_align_cal", "left", "Time display alignment.", "string"),
        ("time_label", "🕐", "Time display label/icon.\n"
         "Customize the icon shown before the time.", "string"),
        ("show_seconds_cal", True, "Show seconds in time display.", "bool"),
        ("show_ampm_cal", False, "Show AM/PM in 12-hour format.", "bool"),
        ("timezone_label", True, "Show timezone name in time line.", "bool"),
        # Lunar
        ("lunar_enabled", True, "Show Chinese lunar calendar date.\n"
         "Displays lunar year, month, day below the calendar grid.", "bool"),
        ("lunar_format", "full", "Lunar date format.\n"
         "- full:    Complete lunar date (year, month, day, zodiac)\n"
         "- short:   Short lunar date (month + day)\n"
         "- minimal: Just the lunar day", "string"),
        ("lunar_color", "", "Lunar date text color.", "string"),
        ("lunar_style_cal", "", "Lunar date display style.", "string"),
        ("lunar_align", "left", "Lunar date alignment in its line.", "string"),
        ("lunar_position", "below", "Lunar info position relative to calendar.\n"
         "- below:  Below the calendar grid\n"
         "- inline: Same line as month header\n"
         "- right:  To the right of the calendar", "string"),
        ("lunar_detail", "normal", "Lunar detail level.\n"
         "- normal:       Standard lunar info\n"
         "- full:         Full lunar details\n"
         "- festival-only: Only lunar festivals", "string"),
        ("lunar_solar_term", True, "Show Chinese solar terms (节气).\n"
         "24 solar terms that mark seasonal changes.", "bool"),
        ("lunar_festival", True, "Show traditional Chinese festivals.\n"
         "e.g., Spring Festival, Dragon Boat Festival, Mid-Autumn.", "bool"),
        ("lunar_ganzhi", True, "Show Heavenly Stems and Earthly Branches (干支).\n"
         "The Stems-Branches system for year naming.", "bool"),
        ("lunar_animal", True, "Show Chinese zodiac animal name.\n"
         "Rat, Ox, Tiger, Rabbit, Dragon, Snake, Horse, Goat, Monkey,\n"
         "Rooster, Dog, Pig.", "bool"),
        ("lunar_element", True, "Show Five Elements (Wu Xing) association.\n"
         "Metal, Wood, Water, Fire, Earth.", "bool"),
        ("lunar_year_name", "", "Custom lunar year name override.", "string"),
        ("lunar_month_name", "", "Custom lunar month name override.", "string"),
        ("lunar_day_name", "", "Custom lunar day name override.", "string"),
        ("lunar_header_only", False, "Show lunar info in header only.", "bool"),
        ("lunar_festival_color", "red", "Lunar festival text color.", "string"),
        ("lunar_solar_term_color", "green", "Solar term text color.", "string"),
        ("lunar_ganzhi_color", "", "Ganzhi (stem-branch) text color.", "string"),
        ("lunar_animal_color", "", "Zodiac animal text color.", "string"),
        ("lunar_element_color", "", "Five element text color.", "string"),
        ("lunar_show_festivals_list", True, "Show list of upcoming festivals.", "bool"),
        ("lunar_festival_count", 5, "Number of upcoming festivals to show.", "int"),
        ("lunar_show_season", True, "Show current season info.", "bool"),
        ("lunar_season_format", "long", "Season name format: short, long.", "string"),
        ("lunar_holiday_region", "CN", "Region for holiday data.", "string"),
        ("lunar_show_holidays", True, "Show public holidays.", "bool"),
        ("cell_alt_color", "", "Alternating cell color (zebra striping).", "string"),
        ("cell_alt_bg", "", "Alternating cell background color.", "string"),
        ("cell_hover_color", "", "Cell hover highlight color.", "string"),
        ("cell_today_bold", True, "Bold today's date number.", "bool"),
        ("cell_today_underline", False, "Underline today's date.", "bool"),
        ("cell_today_reverse", False, "Reverse video for today's date.", "bool"),
        ("cell_weekend_bold", False, "Bold weekend day numbers.", "bool"),
        ("cell_weekend_underline", False, "Underline weekend day numbers.", "bool"),
        ("cell_holiday_bold", True, "Bold holiday dates.", "bool"),
        ("cell_empty_char", " ", "Character for empty calendar cells.", "string"),
        ("month_header_style", "default", "Month header display style.", "string"),
        ("month_header_color", "", "Month header text color.", "string"),
        ("month_header_bg", "", "Month header background color.", "string"),
        ("month_header_align", "center", "Month header alignment.", "string"),
        ("month_header_bold", True, "Bold month header text.", "bool"),
        ("month_header_format", "{icon}{month} {year}", "Month header format template.", "string"),
        ("month_header_icon", "", "Month header icon override.", "string"),
        ("year_header_style", "default", "Year view header style.", "string"),
        ("year_header_color", "", "Year header text color.", "string"),
        ("year_grid_columns", 3, "Number of months per row in year view.", "int"),
        ("year_grid_spacing", 2, "Spacing between months in year view.", "int"),
        ("calendar_timeout", 5, "Calendar data fetch timeout in seconds.", "int"),
        ("calendar_retry", 2, "Calendar data fetch retry count.", "int"),
        ("calendar_show_events_list", True, "Show events list below calendar.", "bool"),
        ("calendar_event_max", 5, "Maximum events to show in list.", "int"),
        ("calendar_event_format", "{time} {title}", "Event line format template.", "string"),
        ("calendar_event_color", "", "Event text color.", "string"),
        ("calendar_event_icon", "📌", "Event marker icon.", "string"),
    ]
    for k, v, d, u in calendar_items:
        parts.append(_param(k, v, d, u))
        parts.append("")

    # ── [language] section (100+ lines) ──
    parts.append(_section("language", [
        "Localization and internationalization settings.",
        "",
        "Controls display language, locale formats, timezone,",
        "calendar system type, and number formatting.",
        "",
        "Supported languages: en, zh, ja, ko, de, fr, es, pt, ru, ar.",
        "More languages available via translation plugins.",
    ]))
    parts.append("")
    parts.append("[language]\n")

    lang_items = [
        ("locale", "en", "Primary locale/language code.\n"
         "Determines output language and date/number formats.\n"
         "Options: en, zh, ja, ko, de, fr, es, pt, ru, ar.", "string"),
        ("lang", "en", "Language override (same as locale).\n"
         "Takes precedence over locale for language selection.", "string"),
        ("timezone", "auto", "Timezone for time display.\n"
         "- auto:      Detect from system settings\n"
         "- IANA name: e.g., 'Asia/Shanghai', 'America/New_York'\n"
         "- UTC offset: e.g., 'UTC+8', 'UTC-5'", "string"),
        ("timezone_name", "", "Custom timezone display label.\n"
         "Override the timezone text shown in output.\n"
         "Example: 'CST', '北京时间', 'EST'.", "string"),
        ("time_format", "24h", "Time display format preference.\n"
         "- 12h:      12-hour with AM/PM\n"
         "- 24h:      24-hour (military)\n"
         "- iso:      ISO 8601 format (HH:MM:SS)\n"
         "- relative: Relative time ('2h ago')", "string"),
        ("date_format", "iso", "Date display format preference.\n"
         "- iso:      YYYY-MM-DD (ISO 8601)\n"
         "- us:       MM/DD/YYYY (United States)\n"
         "- eu:       DD.MM.YYYY (European)\n"
         "- jp:       YYYY年MM月DD日 (Japanese)\n"
         "- cn:       YYYY年MM月DD日 (Chinese)\n"
         "- relative: Relative date ('3 days ago')", "string"),
        ("date_style", "normal", "Date style/length preference.\n"
         "- normal: Standard date representation\n"
         "- short:  Compact date format\n"
         "- full:   Verbose date format\n"
         "- ordinal: With ordinal suffixes (1st, 2nd, 3rd)", "string"),
        ("weekday_style", "short", "Weekday name display style.\n"
         "- short: Abbreviated (Mon, Tue, Wed)\n"
         "- long:  Full name (Monday, Tuesday)\n"
         "- min:   Minimum (M, T, W, T, F, S, S)", "string"),
        ("month_style", "short", "Month name display style.\n"
         "- short:   Abbreviated (Jan, Feb, Mar)\n"
         "- long:    Full name (January, February)\n"
         "- numeric: Numeric (1, 2, 3)", "string"),
        ("number_format", "western", "Number display system.\n"
         "- western: Arabic numerals (1, 2, 3)\n"
         "- arabic:  Arabic-Indic digits (١, ٢, ٣)\n"
         "- chinese: Chinese numerals (一, 二, 三)\n"
         "- roman:   Roman numerals (I, II, III)", "string"),
        ("numeric_system", "western", "Numeric system override.", "string"),
        ("calendar_locale", "", "Calendar locale override.\n"
         "Force calendar names/dates to a specific locale.", "string"),
        ("translation_file", "", "Custom translation file path.\n"
         "JSON or TOML file with translation key-value pairs.\n"
         "Overrides built-in translations for the selected locale.", "string"),
        ("encoding", "utf-8", "Output text encoding.\n"
         "Default: utf-8 (recommended for Unicode support).\n"
         "Common: utf-8, gbk (Chinese Windows), latin-1.", "string"),
        ("time_label_lang", "", "Custom time label in native language.\n"
         "Override the 'Time' label text.", "string"),
        ("date_label_lang", "", "Custom date label in native language.", "string"),
        ("lunar_label_lang", "", "Custom lunar date label.", "string"),
        ("weather_label_lang", "", "Custom weather section label.", "string"),
        ("fortune_label_lang", "", "Custom fortune section label.", "string"),
        ("ascii_label_lang", "", "Custom ASCII art section label.", "string"),
        ("calendar_label_lang", "", "Custom calendar section label.", "string"),
    ]
    for k, v, d, u in lang_items:
        parts.append(_param(k, v, d, u))
        parts.append("")

    # ── [output] section (150+ lines) ──
    parts.append(_section("output", [
        "Output behavior, caching, and logging settings.",
        "",
        "Controls application behavior: output mode, caching strategy,",
        "logging preferences, and error handling.",
    ]))
    parts.append("")
    parts.append("[output]\n")

    output_items = [
        ("mode", "console", "Output mode/destination.\n"
         "- console: Standard terminal output\n"
         "- json:    JSON formatted output\n"
         "- silent:  No output (quiet mode)\n"
         "- pipe:    Machine-friendly piped output", "string"),
        ("color", True, "Enable/disable all color output.\n"
         "When disabled, output is plain monochrome text.", "bool"),
        ("emoji", True, "Enable/disable emoji display.\n"
         "When disabled, emoji characters are removed from output.", "bool"),
        ("verbose", False, "Verbose output mode.\n"
         "Shows additional details, status messages, and progress.\n"
         "Useful for debugging or understanding what's happening.", "bool"),
        ("debug", False, "Debug mode.\n"
         "Enables detailed debug messages and diagnostics.\n"
         "Only enable when troubleshooting issues.", "bool"),
        ("quiet", False, "Quiet mode (minimal output).\n"
         "Suppresses non-essential messages and decorative elements.", "bool"),
        ("log_level", "info", "Log message level threshold.\n"
         "- debug:   All messages including debug\n"
         "- info:    Informational messages\n"
         "- warning: Warnings and above\n"
         "- error:   Errors only\n"
         "- critical: Critical errors only", "string"),
        ("log_file", "", "Log file path for persistent logs.\n"
         "Leave empty for console-only logging.\n"
         "All log messages are written to this file.", "string"),
        ("log_format", "", "Custom log message format.\n"
         "Default: '[{level}] {message}'. Variables: {level}, {time}, {message}.", "string"),
        ("log_rotate", False, "Enable log file rotation.\n"
         "When enabled, logs are rotated when they exceed max_size.", "bool"),
        ("log_max_size", 10485760, "Maximum log file size before rotation.\n"
         "Value in bytes. Default: 10 MB (10485760 bytes).", "int"),
        ("log_backup_count", 5, "Number of rotated log files to retain.\n"
         "Older rotated logs beyond this count are deleted.", "int"),
        ("cache_ttl", 1800, "Cache time-to-live in seconds.\n"
         "How long cached data is considered fresh.\n"
         "Default: 1800 (30 minutes). Set to 0 to disable caching.", "int"),
        ("use_cache", True, "Enable/disable caching system.\n"
         "When enabled, API responses are cached to reduce requests.\n"
         "When disabled, fresh data is always fetched.", "bool"),
        ("cache_dir", "", "Cache storage directory path.\n"
         "Leave empty for automatic location (~/.today/cache/).", "string"),
        ("cache_max_size", 104857600, "Maximum cache size in bytes.\n"
         "Old cache entries are evicted when this limit is exceeded.\n"
         "Default: 100 MB (104857600 bytes).", "int"),
        ("cache_cleanup", True, "Auto-cleanup expired cache entries.\n"
         "Periodically removes stale cached data.", "bool"),
        ("offline", False, "Force offline mode.\n"
         "When enabled, no network requests are made.\n"
         "Only cached data is used.", "bool"),
        ("compact_output", False, "Compact output (reduces whitespace).\n"
         "Removes unnecessary blank lines and spacing.", "bool"),
        ("machine_readable", False, "Machine-readable output format.\n"
         "Structured output suitable for programmatic parsing.", "bool"),
        ("progress", True, "Show progress indicators for long operations.\n"
         "Spinner or progress bars for network fetches.", "bool"),
        ("spinner", True, "Show animated spinner during operations.\n"
         "Visual indicator that work is in progress.", "bool"),
        ("pager", False, "Use system pager for output.\n"
         "Pipes output through 'less', 'more', or equivalent.\n"
         "Useful for very long output.", "bool"),
        ("dry_run", False, "Dry run mode (simulate without side effects).\n"
         "No actual API calls or file modifications are made.", "bool"),
        ("simulate", False, "Simulate operations for testing.\n"
         "Shows what would happen without executing actions.", "bool"),
        ("strict", False, "Strict validation mode.\n"
         "Fails on any configuration or data issues.\n"
         "Useful for development and testing.", "bool"),
        ("permissive", False, "Permissive/lenient mode.\n"
         "Silently handles minor errors and continues.\n"
         "Opposite of strict mode.", "bool"),
        ("ignore_errors", False, "Ignore non-fatal errors.\n"
         "Continue execution even when errors occur.", "bool"),
        ("continue_on_error", False, "Continue execution on errors.\n"
         "Attempt to process remaining sections even if one fails.", "bool"),
        ("fail_fast", True, "Stop on first error.\n"
         "When enabled, execution halts at the first error encountered.", "bool"),
        ("stop_on_error", True, "Stop execution on any error.\n"
         "Similar to fail_fast but specifically for errors vs warnings.", "bool"),
        ("show_stats", False, "Show execution statistics.\n"
         "Displays timing, memory, and performance metrics.", "bool"),
        ("show_status", False, "Show status messages during execution.\n"
         "Informational status updates as operations proceed.", "bool"),
        ("show_report", False, "Show execution summary report.\n"
         "Detailed report of what was executed and results.", "bool"),
        ("show_summary_output", False, "Show output content summary.\n"
         "Brief summary of what was displayed.", "bool"),
        ("error_color", "red", "Color for error messages.", "string"),
        ("warning_color", "yellow", "Color for warning messages.", "string"),
        ("info_color", "cyan", "Color for informational messages.", "string"),
        ("success_color", "green", "Color for success messages.", "string"),
        ("line_wrapping", True, "Enable soft line wrapping for long text.\n"
         "Long lines are wrapped at terminal width.", "bool"),
        ("line_padding_output", 0, "Extra blank lines between output lines.\n"
         "Adds vertical spacing within content.", "int"),
    ]
    for k, v, d, u in output_items:
        parts.append(_param(k, v, d, u))
        parts.append("")

    # ── [network] section (100+ lines) ──
    parts.append(_section("network", [
        "Network and HTTP connection settings.",
        "",
        "Controls proxy configuration, timeouts, retry behavior,",
        "TLS/SSL settings, and rate limiting for API requests.",
    ]))
    parts.append("")
    parts.append("[network]\n")

    net_items = [
        ("proxy", "", "Primary HTTP/HTTPS proxy URL.\n"
         "Format: http://user:pass@host:port\n"
         "Empty = no proxy (direct connection).", "string"),
        ("proxy_http", "", "Separate HTTP proxy URL.\n"
         "Only used for HTTP URLs. Overrides proxy for HTTP.", "string"),
        ("proxy_https", "", "Separate HTTPS proxy URL.\n"
         "Only used for HTTPS URLs. Overrides proxy for HTTPS.", "string"),
        ("proxy_socks", "", "SOCKS proxy URL.\n"
         "Format: socks5://user:pass@host:port\n"
         "All traffic goes through the SOCKS proxy.", "string"),
        ("proxy_auth", "", "Proxy authentication credentials.\n"
         "Format: username:password\n"
         "Used if the proxy requires authentication.", "string"),
        ("proxy_enabled", False, "Enable proxy usage.\n"
         "When disabled, all proxy settings are ignored.", "bool"),
        ("no_proxy", "", "Domains to bypass proxy for.\n"
         "Comma-separated list of domains or CIDR ranges.\n"
         "Example: 'localhost,127.0.0.1,.local'.", "string"),
        ("timeout", 10, "Global request timeout in seconds.\n"
         "Maximum time to wait for a complete response.", "int"),
        ("connect_timeout", 5, "Connection establishment timeout.\n"
         "Time to wait for TCP connection to establish.", "int"),
        ("read_timeout", 10, "Data read timeout.\n"
         "Time to wait between data packets being received.", "int"),
        ("write_timeout", 10, "Data write timeout.\n"
         "Time to wait for upload data to be acknowledged.", "int"),
        ("retry", 3, "Number of automatic retry attempts on failure.", "int"),
        ("retry_delay", 0.5, "Initial delay before first retry (seconds).\n"
         "Each subsequent retry may increase this delay.", "float"),
        ("retry_backoff", 2.0, "Retry delay multiplier (exponential backoff).\n"
         "Each retry waits: delay * backoff^retry_count.", "float"),
        ("max_retries", 5, "Absolute maximum number of retries.\n"
         "Hard limit regardless of the retry setting.", "int"),
        ("user_agent", "", "Custom HTTP User-Agent header string.\n"
         "Override the default browser-like user agent.", "string"),
        ("dns", "", "Custom DNS server address.\n"
         "Format: IP address (e.g., '8.8.8.8').\n"
         "Empty = use system DNS.", "string"),
        ("dns_timeout", 5, "DNS resolution timeout in seconds.", "int"),
        ("tls_enabled", True, "Enable TLS/SSL for HTTPS connections.", "bool"),
        ("tls_verify", True, "Verify TLS/SSL certificates.\n"
         "Disable for self-signed certificates (not recommended).", "bool"),
        ("tls_cert", "", "TLS client certificate file path.\n"
         "For mutual TLS authentication.", "string"),
        ("tls_key", "", "TLS client private key file path.", "string"),
        ("tls_ca", "", "TLS Certificate Authority bundle path.\n"
         "Custom CA for internal/private certificates.", "string"),
        ("http_version", "1.1", "HTTP protocol version.\n"
         "- 1.0: HTTP/1.0 (legacy)\n"
         "- 1.1: HTTP/1.1 (default)\n"
         "- 2:   HTTP/2", "string"),
        ("http_keepalive", True, "Use HTTP keep-alive connections.\n"
         "Reuses connections for multiple requests.", "bool"),
        ("http_compression", True, "Request compressed responses (gzip).\n"
         "Reduces bandwidth usage at the cost of CPU.", "bool"),
        ("http_cookies", True, "Enable HTTP cookie handling.\n"
         "Persists cookies across multiple requests.", "bool"),
        ("http_redirect", True, "Automatically follow HTTP redirects.", "bool"),
        ("http_redirect_max", 10, "Maximum number of redirects to follow.", "int"),
        ("rate_limit", 0, "Request rate limit per second.\n"
         "0 = disabled (no rate limiting).\n"
         "Positive integer = max requests per second.", "int"),
        ("rate_limit_burst", 0, "Rate limit burst allowance.\n"
         "Temporary burst above the rate limit.\n"
         "0 = no burst (strict rate limiting).", "int"),
        ("rate_limit_wait", False, "Wait if rate limited instead of failing.\n"
         "Pauses execution until rate limit resets.", "bool"),
        ("rate_limit_max_wait", 60, "Maximum time to wait for rate limit in seconds.", "int"),
        ("dns_resolver", "system", "DNS resolver to use: system, cloudflare, google, custom.", "string"),
        ("dns_over_https", False, "Use DNS-over-HTTPS for DNS resolution.", "bool"),
        ("dns_over_https_url", "", "Custom DNS-over-HTTPS endpoint URL.", "string"),
        ("ip_version", "any", "IP protocol version: any, 4, 6.", "string"),
        ("ipv4_only", False, "Force IPv4 only connections.", "bool"),
        ("ipv6_only", False, "Force IPv6 only connections.", "bool"),
        ("interface", "", "Network interface to bind to.\n"
         "IP address or interface name.", "string"),
        ("source_address", "", "Source IP address for outgoing connections.", "string"),
        ("tcp_nodelay", True, "Disable Nagle's algorithm (TCP_NODELAY).", "bool"),
        ("tcp_keepalive", True, "Enable TCP keepalive probes.", "bool"),
        ("tcp_keepalive_idle", 60, "TCP keepalive idle time in seconds.", "int"),
        ("tcp_keepalive_interval", 10, "TCP keepalive probe interval in seconds.", "int"),
        ("tcp_keepalive_count", 5, "TCP keepalive probe count before disconnect.", "int"),
        ("http_headers", {}, "Additional HTTP headers for all requests.\n"
         "Format: table of key-value pairs.", "string"),
        ("http_cache", True, "Client-side HTTP caching.\n"
         "Respects Cache-Control headers.", "bool"),
        ("http_cache_ttl", 300, "HTTP cache TTL in seconds for un-cached responses.", "int"),
        ("http_max_connections", 10, "Max concurrent HTTP connections.", "int"),
        ("http_max_connections_per_host", 4, "Max connections per host.", "int"),
        ("http_pool_connections", 10, "Connection pool size.", "int"),
        ("http_pool_maxsize", 20, "Maximum connection pool size.", "int"),
        ("http_pool_block", False, "Block when pool is exhausted (vs. failing).", "bool"),
        ("ssl_ciphers", "", "SSL/TLS cipher suite specification.", "string"),
        ("ssl_min_version", "TLSv1.2", "Minimum TLS version: TLSv1, TLSv1.1, TLSv1.2, TLSv1.3.", "string"),
        ("ssl_max_version", "", "Maximum TLS version.", "string"),
        ("ssl_insecure", False, "Allow insecure SSL connections (not recommended).", "bool"),
        ("ssl_verify_hostname", True, "Verify SSL hostname matches certificate.", "bool"),
        ("ssl_client_cert_type", "PEM", "Client certificate format: PEM, DER, PKCS12.", "string"),
        ("ssl_client_key_type", "PEM", "Client key format: PEM, DER.", "string"),
        ("ssl_ca_cert_data", "", "PEM-encoded CA certificate data (inline).", "string"),
        ("ssl_ca_cert_path", "", "Path to CA certificate bundle file.", "string"),
        ("ssl_crl_file", "", "Certificate Revocation List file path.", "string"),
        ("auth_basic", "", "HTTP Basic auth credentials (user:pass).", "string"),
        ("auth_digest", "", "HTTP Digest auth credentials (user:pass).", "string"),
        ("auth_bearer", "", "HTTP Bearer token for auth.", "string"),
        ("auth_custom_header", "", "Custom auth header name.", "string"),
        ("auth_custom_value", "", "Custom auth header value.", "string"),
        ("cookies_file", "", "Cookie jar file path for persistent cookies.", "string"),
        ("cookies_allow", "", "Comma-separated list of allowed cookie domains.", "string"),
        ("cookies_block", "", "Comma-separated list of blocked cookie domains.", "string"),
        ("request_headers", {}, "Custom request headers for all API calls.\n"
         "Format: table of header_name = 'value' pairs.", "string"),
        ("request_params", {}, "Default query parameters for all requests.\n"
         "Format: table of param_name = 'value' pairs.", "string"),
    ]
    for k, v, d, u in net_items:
        parts.append(_param(k, v, d, u))
        parts.append("")

    # ── [plugins] section (200+ lines) ──
    parts.append(_section("plugins", [
        "Plugin system configuration.",
        "",
        "Plugins extend the functionality of Today CLI. Each plugin is",
        "defined in a .today manifest file that specifies its module,",
        "permissions, and default configuration.",
        "",
        "To create a plugin:",
        "  1. Create a .today file with a [plugin] section",
        "  2. Point 'module' to your Python module path",
        "  3. Optionally add [config] with default settings",
        "  4. Place the .today file in the plugins directory",
        "",
        "Plugin discovery locations:",
        "  - Same directory as today-config.toml",
        "  - ~/.today/plugins/",
        "  - Paths specified in plugin_dir or plugin_path_extra",
    ]))
    parts.append("")
    parts.append("[plugins]\n")

    plugin_items = [
        ("enabled", True, "Master switch for the plugin system.\nWhen disabled, no external plugins are loaded.", "bool"),
        ("safe_mode", False, "Safe mode for plugins.\nRequires explicit permission before each plugin action.\nRecommended for untrusted plugins.", "bool"),
        ("verbose_loading", False, "Show verbose plugin loading messages.\nUseful for debugging plugin discovery issues.", "bool"),
        ("debug_plugins", False, "Enable plugin debug mode.\nDetailed logging of plugin operations.", "bool"),
        ("allow_network", True, "Allow plugins to make network requests.\nRequired for plugins that fetch external data.", "bool"),
        ("allow_filesystem", True, "Allow plugins filesystem read/write access.\nRequired for file-based plugins.", "bool"),
        ("allow_exec", False, "Allow plugins to execute external commands.\nDisabled by default for security reasons.", "bool"),
        ("allow_environment", False, "Allow plugins to read environment variables.\nDisabled by default to protect sensitive data.", "bool"),
        ("max_plugins", 50, "Maximum number of plugins to load.\nPrevents excessive resource usage.", "int"),
        ("plugin_timeout", 30, "Plugin execution timeout in seconds.\nLong-running plugins are terminated if exceeded.", "int"),
        ("plugin_retry", 0, "Plugin retry count on failure.\n0 = no retry, 1+ = retry that many times.", "int"),
        ("plugin_delay", 0, "Delay in seconds between loading each plugin.\nUseful for rate-limiting plugin initialization.", "int"),
        ("cache_plugins", True, "Cache plugin data for faster subsequent loads.\nData is stored in the plugin cache directory.", "bool"),
        ("hot_reload", False, "Hot-reload plugins when their files change.\nUseful during plugin development.", "bool"),
        ("watch_plugins", False, "Watch plugin files for changes.\nRequires hot_reload to be enabled.", "bool"),
        ("plugin_dir", "", "Additional plugin search directory.\nRelative or absolute path to a plugins folder.", "string"),
        ("plugin_path_extra", "", "Extra search paths for plugin discovery.\nSemicolon-separated list of directories.\nExample: '/home/user/plugins;/usr/share/today/plugins'.", "string"),
        ("plugin_whitelist", "", "Comma-separated list of allowed plugin names.\nOnly plugins in this list can be loaded.\nEmpty = allow all.", "string"),
        ("plugin_blacklist", "", "Comma-separated list of blocked plugin names.\nPlugins in this list cannot be loaded.", "string"),
        ("manifest_validate", True, "Validate .today manifest files on load.\nReports any missing or invalid fields.", "bool"),
        ("manifest_strict", False, "Strict validation of .today manifests.\nFails if manifest has unknown fields.", "bool"),
        ("python_version_min", "3.8", "Minimum Python version required by plugins.\nPlugins requiring a higher version will not load.", "string"),
        ("plugin_data_dir", "", "Plugin data storage directory.\nWhere plugins can store persistent data.\nEmpty = ~/.today/plugin_data/.", "string"),
        ("plugin_log_dir", "", "Plugin log file directory.\nWhere plugins write their log files.\nEmpty = use main log location.", "string"),
    ]
    for k, v, d, u in plugin_items:
        parts.append(_param(k, v, d, u))
        parts.append("")

    # Plugin import examples
    parts.append("""
# ============================================================================
# Plugin import files — list .today files to import as plugins
# ============================================================================
# Each plugin is defined in a separate .today manifest file.
# Use the filename (relative to config directory) or an absolute path.
#
# Plugin format (.today):
#   [plugin]
#   name = "my-plugin"
#   version = "1.0.0"
#   description = "My plugin description"
#   module = "my_plugin_module"
#   enabled = true
#
#   [permissions]
#   network = false
#   filesystem = true
#
#   [config]
#   option1 = "value1"
#   option2 = 42
#
# Examples:
#   import-plugin = "example-plugin.today"
#   import-plugin = "C:/Users/me/.today/plugins/custom-plugin.today"
#   import-plugin = "./plugins/weather-icons.today"
#   import-plugin = "fortune-plus.today"
# ============================================================================

# import-plugin = "my-ascii-theme.today"
# import-plugin = "./plugins/advanced-weather.today"
# import-plugin = "C:/Users/user/.today/plugins/fortune-tarot.today"
# import-plugin = "calendar-extras.today"
# import-plugin = "aqi-notifier.today"

""")

    # Plugin config examples (40+ lines)
    parts.append("""
# ============================================================================
# Plugin configuration — per-plugin settings
# ============================================================================
# Each plugin can have its own configuration section. Use [plugin-config.<name>]
# to configure individual plugins. Plugin names must match the 'name' field
# in the plugin's .today manifest file.
#
# Plugin config sections are loaded by their respective plugins.
# Leave empty lines between different plugin configurations for readability.
#
# Example plugin configurations:
# ============================================================================

# [plugin-config.weather-icons]
# Plugin: weather-icons.today
# Description: Custom weather icon set
# style = "colorful"
# size = "large"
# animated = false
# colorized = true
# icon_format = "emoji"

# [plugin-config.fortune-plus]
# Plugin: fortune-plus.today
# Description: Expanded fortune-telling with tarot cards
# deck_type = "tarot"
# card_count = 3
# reversed_cards = true
# interpretation = "detailed"
# spread = "celtic-cross"
# language = "en"

# [plugin-config.calendar-extras]
# Plugin: calendar-extras.today
# Description: Additional calendar features
# show_festivals = true
# show_events = true
# event_source = "ical"
# calendar_file = "~/.today/calendar.ics"
# holiday_region = "CN"
# show_phases = true

# [plugin-config.ascii-effects]
# Plugin: ascii-effects.today
# Description: Additional ASCII art effects
# effect = "neon"
# intensity = 0.8
# color = "cyan"
# animation_speed = "medium"
# glow_radius = 3

# [plugin-config.aqi-notifier]
# Plugin: aqi-notifier.today
# Description: AQI threshold notifications
# threshold = 100
# notifications = true
# sound = "chime"
# popup = false
# daily_summary = true

# [plugin-config.time-travel]
# Plugin: time-travel.today
# Description: Historical date information
# show_historical = true
# historical_year = 0
# show_events_history = true
# event_category = "all"

# [plugin-config.weather-alerts]
# Plugin: weather-alerts.today
# Description: Enhanced weather alert system
# push_notifications = true
# email_alerts = false
# sms_alerts = false
# alert_sound = "alarm"
# min_severity = "moderate"

# [plugin-config.stock-ticker]
# Plugin: stock-ticker.today
# Description: Stock market ticker display
# symbols = ["AAPL", "GOOGL", "MSFT"]
# refresh_interval = 300
# show_change = true
# show_percent = true
# currency = "USD"

""")

    # ── [debug] section (80+ lines) ──
    parts.append(_section("debug", [
        "Debug and diagnostic settings.",
        "",
        "Controls debugging, profiling, and diagnostic features.",
        "Use these options when troubleshooting issues or developing plugins.",
    ]))
    parts.append("")
    parts.append("[debug]\n")

    debug_items = [
        ("level", "info", "Debug logging level threshold.\n"
         "- debug:    Verbose debug messages\n"
         "- info:     General information\n"
         "- warning:  Warnings only\n"
         "- error:    Errors only\n"
         "- critical: Critical errors only", "string"),
        ("log_file_debug", "", "Separate debug log file path.\n"
         "Writes debug-level messages to this file.\n"
         "Leave empty to use the main log file.", "string"),
        ("no_color_debug", False, "Disable color in debug output.\n"
         "Useful for log files that don't support ANSI codes.", "bool"),
        ("trace", False, "Enable execution tracing.\n"
         "Records function calls and their arguments.\n"
         "Very verbose — use only for deep debugging.", "bool"),
        ("profile", False, "Enable execution profiling.\n"
         "Measures time spent in each function.\n"
         "Useful for identifying performance bottlenecks.", "bool"),
        ("memory", False, "Show memory usage statistics.\n"
         "Reports memory consumption at key points.", "bool"),
        ("execution_time", False, "Show execution timing information.\n"
         "Reports how long each section/operation took.", "bool"),
        ("diagnostics", False, "Run diagnostics on startup.\n"
         "Checks system environment and configuration.", "bool"),
        ("config_check", False, "Validate configuration on startup.\n"
         "Reports any misconfigured or invalid settings.", "bool"),
        ("doctor", False, "Run system health check.\n"
         "Comprehensive system and environment verification.", "bool"),
        ("env_info", False, "Show environment information.\n"
         "Display OS, Python version, terminal info.", "bool"),
        ("sys_info", False, "Show system information.\n"
         "CPU, memory, disk, network details.", "bool"),
        ("python_info", False, "Show Python runtime information.\n"
         "Version, paths, installed packages.", "bool"),
        ("verbose_validation", False, "Verbose configuration validation.\n"
         "Detailed validation messages for each config key.", "bool"),
        ("dump_config", False, "Dump resolved configuration to output.\n"
         "Shows the final merged configuration values.", "bool"),
        ("dump_args", False, "Dump parsed command-line arguments.\n"
         "Shows all argument values after parsing.", "bool"),
        ("dump_tree", False, "Dump configuration as a tree structure.\n"
         "Hierarchical view of all config sections.", "bool"),
        ("show_warnings", True, "Show warning messages during execution.\n"
         "Disables warning output when set to false.", "bool"),
        ("strict_validation", False, "Strict configuration validation mode.\n"
         "Fails on any invalid or unknown configuration keys.", "bool"),
        ("config_schema_check", False, "Validate config against schema.\n"
         "Reports any values that don't match expected types.", "bool"),
        ("debug_api_calls", False, "Log all API call details.\n"
         "Includes URLs, headers, and response times.", "bool"),
        ("debug_http_headers", False, "Log HTTP request/response headers.", "bool"),
        ("debug_cache_operations", False, "Log cache read/write/evict operations.", "bool"),
        ("debug_plugin_operations", False, "Log all plugin loading and execution.", "bool"),
        ("debug_i18n", False, "Log i18n translation lookups.", "bool"),
        ("debug_config_loading", False, "Log config file loading details.", "bool"),
        ("debug_arg_parsing", False, "Log argument parsing steps.", "bool"),
        ("debug_color_calc", False, "Log color calculation and theme application.", "bool"),
        ("debug_font_loading", False, "Log font discovery and loading.", "bool"),
        ("debug_gradient_calc", False, "Log gradient color calculations.", "bool"),
        ("debug_lunar_calc", False, "Log lunar calendar calculations.", "bool"),
        ("debug_fortune_calc", False, "Log fortune calculation steps.", "bool"),
        ("debug_weather_data", False, "Log raw weather API response data.", "bool"),
        ("debug_weather_parse", False, "Log weather data parsing steps.", "bool"),
        ("debug_network", False, "Log network request/response details.", "bool"),
        ("debug_performance", False, "Log performance measurements.", "bool"),
        ("debug_memory_trace", False, "Log memory allocation events.", "bool"),
        ("debug_file_ops", False, "Log filesystem operations.", "bool"),
        ("debug_terminal", False, "Log terminal capability detection.", "bool"),
        ("debug_unicode", False, "Log Unicode encoding/decoding attempts.", "bool"),
        ("benchmark_mode", False, "Run in benchmark mode (measure everything).", "bool"),
        ("benchmark_iterations", 10, "Number of benchmark iterations.", "int"),
        ("benchmark_output", "table", "Benchmark output format: table, json, csv.", "string"),
        ("benchmark_warmup", 3, "Number of warmup iterations before measuring.", "int"),
        ("benchmark_detail", "summary", "Benchmark detail level: summary, detailed, full.", "string"),
        ("benchmark_compare", False, "Compare benchmark results with previous runs.", "bool"),
        ("benchmark_compare_file", "", "Previous benchmark results file for comparison.", "string"),
        ("benchmark_chart", False, "Show benchmark results as ASCII chart.", "bool"),
        ("benchmark_chart_style", "bar", "Benchmark chart style: bar, line, scatter.", "string"),
        ("benchmark_save", False, "Save benchmark results to file.", "bool"),
        ("benchmark_save_file", "", "Benchmark results output file path.", "string"),
        ("benchmark_format_save", "json", "Format for saved benchmark: json, csv, toml.", "string"),
        ("progress_style", "bar", "Progress indicator style: bar, spinner, dots, percent.", "string"),
        ("progress_width", 30, "Progress bar width in characters.", "int"),
        ("progress_fill_char", "█", "Progress bar fill character.", "string"),
        ("progress_empty_char", "░", "Progress bar empty character.", "string"),
        ("progress_show_percent", True, "Show percentage in progress bar.", "bool"),
        ("progress_show_time", True, "Show elapsed/remaining time in progress.", "bool"),
        ("progress_show_spinner", True, "Show spinning indicator during progress.", "bool"),
        ("progress_color_bar", "", "Progress bar color override.", "string"),
        ("progress_color_text", "", "Progress text color override.", "string"),
    ]
    for k, v, d, u in debug_items:
        parts.append(_param(k, v, d, u))
        parts.append("")

    # ── [presets] section (50+ lines) ──
    parts.append(_section("presets", [
        "Preset/profile management settings.",
        "",
        "Presets allow saving and loading named groups of settings.",
        "Useful for switching between different output styles or configurations.",
    ]))
    parts.append("")
    parts.append("[presets]\n")

    preset_items = [
        ("active", "", "Active preset name to use.\n"
         "Leave empty for default (no preset).", "string"),
        ("auto_load", "", "Preset to auto-load on startup.\n"
         "If set, this preset is applied on every launch.", "string"),
        ("auto_save", False, "Auto-save current settings as a preset on exit.\n"
         "Creates or updates the auto-save preset.", "bool"),
        ("dir", "", "Preset storage directory.\n"
         "Where preset files are stored.\n"
         "Empty = ~/.today/presets/.", "string"),
        ("format_presets", "toml", "Preset file format.\n"
         "- toml: TOML format (default)\n"
         "- json: JSON format\n"
         "- yaml: YAML format (requires PyYAML)", "string"),
        ("overwrite", False, "Allow overwriting existing preset files.\n"
         "When false, prompts before overwriting.", "bool"),
        ("protect", False, "Protect presets from being overwritten.\n"
         "Presets are read-only after creation.", "bool"),
        ("read_only_presets", False, "Load all presets in read-only mode.\n"
         "Changes are not saved back.", "bool"),
        ("prompt_before_overwrite", True, "Show confirmation prompt before overwriting.\n"
         "User must confirm before a preset is overwritten.", "bool"),
        ("max_presets", 50, "Maximum number of presets to store.\n"
         "Oldest presets are removed when this limit is exceeded.", "int"),
        ("preset_auto_backup", False, "Auto-backup preset before overwrite.\n"
         "Creates a .backup file before saving changes.", "bool"),
        ("preset_compress", False, "Compress preset files (gzip).", "bool"),
        ("preset_encrypt", False, "Encrypt preset files with password.", "bool"),
        ("preset_password", "", "Password for encrypted presets.", "string"),
        ("preset_verify_on_load", True, "Verify preset integrity on load.", "bool"),
        ("preset_verify_on_save", True, "Verify preset integrity on save.", "bool"),
        ("preset_checksum", True, "Include checksum in preset files.", "bool"),
        ("preset_checksum_algo", "sha256", "Checksum algorithm: sha256, sha512, md5.", "string"),
        ("preset_sign", False, "Sign preset files for authenticity.", "bool"),
        ("preset_sign_key", "", "Signing key path for preset verification.", "string"),
        ("preset_export_include_secrets", False, "Include secrets when exporting presets.", "bool"),
        ("preset_import_validate", True, "Validate presets before importing.", "bool"),
        ("preset_list_format", "table", "Preset list display format: table, list, json.", "string"),
        ("preset_list_sort", "name", "Preset sort order: name, date, size.", "string"),
        ("preset_list_reverse", False, "Reverse preset list order.", "bool"),
        ("preset_default_name", "my-preset", "Default name for new presets.", "string"),
        ("preset_auto_name", True, "Auto-generate preset names from date.", "bool"),
        ("preset_date_format", "YYYY-MM-DD", "Date format in auto-generated preset names.", "string"),
        ("preset_show_preview", True, "Show preset preview before applying.", "bool"),
        ("preset_diff_on_apply", False, "Show diff when applying presets.", "bool"),
    ]
    for k, v, d, u in preset_items:
        parts.append(_param(k, v, d, u))
        parts.append("")

    # ── Footer (30 lines) ──
    parts.append("""
# ============================================================================
# End of configuration file
# ============================================================================
#
# Thank you for using Today CLI!
#
# This configuration file has been auto-generated with all available options
# commented out. To customize your experience:
#
#   1. Uncomment the lines you want to enable
#   2. Adjust the values to your preference
#   3. Save the file and re-run 'today'
#
# Quick configuration via command line:
#   today --config-set <key>=<value>
#
# Example:
#   today --config-set language.lang=zh
#   today --config-set display.color_theme=dark
#   today --config-set weather.default_city="Shanghai"
#
# For more information, visit:
#   https://opencode.ai
#
# To see all available CLI options:
#   today --help-all
#
# To list all available configuration keys:
#   today --config-list
#
# ============================================================================
""")

    return "\n".join(parts)
