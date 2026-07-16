# Usage Examples

## Basic Usage

```bash
# Display full dashboard (default tarty1 font)
today

# With custom font
today --font "3d_diagonal"
today --font "big"
today -f "bubble"
```

## Calendar

```bash
# Specific month and year
today --month 12 --year 2025

# Short form
today -m 6 -y 2024

# Without lunar info
today --no-lunar
```

## Weather

```bash
# Show weather for default city
today --weather

# Specific city
today --weather --city "Shanghai"
today -w -c "New York"

# Fahrenheit
today --weather --city "London" --unit fahrenheit
```

## Fortune

```bash
# Show fortune only
today --fortune

# With specific algorithm
today --fortune --algorithm zen
today -a modern

# Minimal fortune display
today --fortune --no-advice
```

## Combined Options

```bash
# Calendar + weather + fortune
today -m 12 -y 2025 -w -c "Tokyo" -f "3d_diagonal"

# Quick weather check
today -w only

# Full customization
today --font "cyberlarge" --algorithm zen --city "Paris" --month 6 --year 2024
```

## Configuration

```bash
# Use custom config file
today --config /path/to/custom/config.yaml
today -C ~/.today/production.yaml
```

## Font Listing

```bash
# List all available fonts
today --list-fonts
```

## Help

```bash
# Display help
today --help

# Version info
today --version
```

## Sample Output

```
$ today

  ████████╗ ██████╗ ██████╗  █████╗ ██╗   ██╗
  ╚══██╔══╝██╔═══██╗██╔══██╗██╔══██╗╚██╗ ██╔╝
     ██║   ██║   ██║██║  ██║███████║ ╚████╔╝
     ██║   ██║   ██║██║  ██║██╔══██║  ╚██╔╝
     ██║   ╚██████╔╝██████╔╝██║  ██║   ██║
     ╚═╝    ╚═════╝ ╚═════╝ ╚═╝  ╚═╝   ╚═╝

  January 2024
  Mo Tu We Th Fr Sa Su
   1  2  3  4  5  6  7
   8  9 10 11 12 13 14
  15 16 17 18 19 20 21
  22 23 24 25 26 27 28
  29 30 31

  🌟 Fortune: GoodLuck
  Daily Advice:
    • Excellent day for important decisions

  ☀️ Weather in Beijing: Clear, 22.5°C
```
