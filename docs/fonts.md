# Font Usage Guide

## Default Font

The default font is **tarty1**. This is set in the configuration defaults
and can be overridden via command line or config file.

## Changing Fonts

### Command Line

```bash
# Use default tarty1 font
today

# Use a specific font
today --font "3d_diagonal"
today --font "big"
today --font "bubble"
```

### Configuration

```yaml
today:
  display:
    font: "tarty1"  # Change this to any available font
```

## Font Categories

### 3D Fonts
- 3-d, 3d_diagonal, 3x5, 4x4_offr

### Tarty Font Family (90+ variations)
- tarty1 (default) through tarty99
- Various styles and sizes

### Digital & Cyber
- cyberlarge, cybermedium, cybersmall
- digital, computer, lcd

### Script & Handwriting
- cursive, handwriting1-3
- script, slscript, smscript

### Decorative
- bubble, chunky, graffiti
- shadow, starwars, doom

### Mini & Tiny
- mini, tiny, tiny2, tiny_caps

### Symbol Fonts
- emoji, symbols, tic
- morse, binary, hex

## Listing All Fonts

```bash
today --list-fonts
```

This displays all 400+ available fonts from the art library.

## Font Support

Today supports all fonts available in the `art` library (400+ fonts).
Additional fonts can be added by installing font packages or
contributing to the art library.
