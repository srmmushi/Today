# Today CLI

A beautiful, feature-rich command-line tool for your daily information needs.

## Features

- **Calendar Display** - Monthly calendar with today highlighted, lunar calendar support
- **ASCII Art Title** - 400+ fonts with color gradient effects (default: tarty1)
- **Daily Fortune** - Fortune calculation with multiple algorithms (classical, modern, zen)
- **Weather Info** - Current weather with auto-location or manual city input
- **Color Output** - Full terminal color support with emoji icons
- **Configurable** - YAML/TOML configuration file support

## Installation

### Quick Install

```bash
pip install today-cli
```

### From Source

```bash
git clone https://github.com/yourusername/today
cd today
pip install -e .
```

### Using Install Script

```bash
chmod +x scripts/install.sh
./scripts/install.sh
```

## Usage

```bash
# Basic usage (default tarty1 font)
today

# Specific month/year with custom font
today --month 12 --year 2025 --font "big"

# Show weather with city
today --weather --city "Shanghai"

# Fortune only
today --fortune

# Custom config
today --config ~/.today/config.yaml

# List all fonts
today --list-fonts
```

## Configuration

Configuration file: `~/.today/config.yaml`

```yaml
today:
  display:
    font: "tarty1"           # Default: tarty1
    color_theme: "auto"       # auto, dark, light
    show_icons: true
    show_lunar: true

  weather:
    enabled: true
    default_city: "Beijing"
    unit: "celsius"

  fortune:
    algorithm: "classical"    # classical, modern, zen
    show_advice: true
    detail_level: "normal"

  calendar:
    week_start: "monday"      # monday, sunday
    highlight_today: true
    show_week_numbers: false
```

### Configuration Precedence

1. Command-line arguments (highest)
2. User config file (`~/.today/config.yaml` or `.toml`)
3. Default values

## Available Fonts

The default font is **tarty1** (configured in `today/config/defaults.py`).
All 400+ fonts from the [art](https://pypi.org/project/art/) library are supported.

List all fonts:
```bash
today --list-fonts
```

Change font:
```bash
today --font "3d_diagonal"
today --font "big"
today -f "bubble"
```

## Project Structure

```
today/
├── today/
│   ├── __init__.py          # Package init, version
│   ├── __main__.py          # Entry point
│   ├── cli/                 # CLI argument parsing
│   ├── config/              # Configuration management
│   ├── core/                # Core functionality
│   │   ├── calendar/        # Calendar display
│   │   ├── ascii/           # ASCII art rendering
│   │   ├── fortune/         # Fortune calculation
│   │   └── weather/         # Weather fetching
│   ├── utils/               # Utility functions
│   ├── plugins/             # Plugin system
│   └── tests/               # Test suite
├── docs/                    # Documentation
├── scripts/                 # Build and install scripts
└── requirements.txt         # Dependencies
```

## Dependencies

- art - ASCII art font rendering (400+ fonts)
- colorama - Terminal color support
- rich - Rich text and table formatting
- requests - HTTP requests for weather API
- pyyaml/toml - Configuration file parsing
- python-dateutil - Date utilities
- pytz - Timezone support
- lunardate - Lunar calendar conversion

## Testing

```bash
python -m pytest today/tests/ -v
```

## License

MIT
