# Configuration Guide

## File Location

Configuration is loaded from `~/.today/config.yaml` or `~/.today/config.toml`.

## Configuration Options

### Display Settings

```yaml
today:
  display:
    font: "tarty1"           # ASCII art font (default: tarty1)
    color_theme: "auto"       # Color theme: auto, dark, light
    show_icons: true          # Enable/disable emoji icons
    show_lunar: true          # Show lunar calendar info
```

### Weather Settings

```yaml
  weather:
    enabled: true             # Enable weather display
    default_city: "Beijing"   # Default city for weather
    unit: "celsius"           # Temperature unit: celsius, fahrenheit
    api_key: ""               # OpenWeatherMap API key (optional)
```

### Fortune Settings

```yaml
  fortune:
    algorithm: "classical"    # Algorithm: classical, modern, zen
    show_advice: true         # Show daily advice
    detail_level: "normal"    # Detail: minimal, normal, detailed
```

### Calendar Settings

```yaml
  calendar:
    week_start: "monday"      # First day: monday, sunday
    highlight_today: true     # Highlight today's date
    show_week_numbers: false  # Show week numbers
```

### ASCII Art Settings

```yaml
  ascii_art:
    gradient_enabled: true    # Enable gradient colors
    gradient_colors:          # Custom gradient colors
      - "red"
      - "yellow"
      - "green"
      - "cyan"
      - "blue"
      - "magenta"
    line_width: 80            # Max line width
```

## Configuration Precedence

1. Command-line arguments (highest priority)
2. User configuration file (~/.today/config.yaml or .toml)
3. Default values (built-in)

## Example: Minimal Configuration

```yaml
today:
  display:
    font: "big"
  weather:
    default_city: "New York"
```

## Environment Variables

- `TODAY_CONFIG`: Path to custom config file
- `TODAY_FONT`: Override default font
- `TODAY_CITY`: Override default city
