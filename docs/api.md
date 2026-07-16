# API Documentation

## Core Modules

### Calendar Module (`today.core.calendar`)

#### CalendarGenerator
- `generate_weeks(year, month, week_start)` -> List of weeks
- `display(year, month, show_lunar)` -> None

#### CalendarFormatter
- `format_month_header(year, month)` -> str
- `format_weekday_headers()` -> str
- `format_week(week_days)` -> str
- `format_lunar_info(year, month, day)` -> str
- `format_calendar_grid(year, month, weeks)` -> str

#### LunarCalendar
- `get_lunar_date(year, month, day)` -> dict
- `_get_year_name(year)` -> str
- `_get_zodiac(year)` -> str

#### DateHighlighter
- `is_today(year, month, day)` -> bool
- `highlight(text, year, month, day)` -> str
- `format_day_number(day, year, month)` -> str

### ASCII Module (`today.core.ascii`)

#### AsciiRenderer
- `render_title(text, font_override)` -> None
- `render_text(text, font)` -> str
- `list_all_fonts()` -> None

#### FontManager
- `get_available_fonts()` -> List[str]
- `is_valid_font(font_name)` -> bool
- `resolve_font(font_name)` -> str
- `get_font_categories()` -> Dict

#### GradientRenderer
- `render_line_gradient(line, line_index, total_lines)` -> str
- `render_char_gradient(text)` -> str
- `apply_gradient_to_lines(text, color_list)` -> str

#### Colorizer
- `solid_color(text, color)` -> str
- `rainbow(text)` -> str
- `alternating_colors(text, colors)` -> str
- `apply_theme(text, theme)` -> str

### Fortune Module (`today.core.fortune`)

#### FortuneCalculator
- `calculate(year, month, day, algorithm)` -> dict
- `display(year, month, day, algorithm)` -> None

#### FortuneAlgorithm
- `calculate(year, month, day, algorithm)` -> Tuple[str, int]
- `get_available_algorithms()` -> list
- `register_algorithm(name, fn)` -> None

#### AdviceGenerator
- `get_advice(fortune_level, count)` -> List[str]
- `get_affirmation()` -> str
- `get_detailed_advice(fortune_level, detail_level)` -> List[str]

#### ZodiakInfo
- `get_western_zodiac(month, day)` -> dict
- `get_chinese_zodiac(year)` -> str
- `get_daily_zodiac_fortune(sign)` -> str

### Weather Module (`today.core.weather`)

#### WeatherFetcher
- `fetch(city)` -> dict
- `display(city)` -> None

#### WeatherParser
- `parse_openweather(data)` -> dict
- `parse_weatherapi(data)` -> dict
- `auto_parse(data)` -> dict

#### WeatherDisplay
- `display(weather_data)` -> None
- `simple_display(weather_data)` -> str

#### LocationDetector
- `detect()` -> dict
- `get_city()` -> str
- `get_coordinates()` -> Tuple[str, str]

## Config Module (`today.config`)

#### ConfigLoader
- `load(config_path)` -> dict
- `get(key, default)` -> Any
- `reload()` -> dict

#### ConfigValidator
- `validate(config)` -> Tuple[bool, List[str], List[str]]
- `merge_with_defaults(user_config, defaults)` -> dict

## Utils Module (`today.utils`)

#### ColorPrinter
- `success(message)` -> None
- `error(message)` -> None
- `info(message)` -> None
- `warning(message)` -> None
- `header(message)` -> None

#### IconManager
- `get(key)` -> str
- `weather_icon(condition)` -> str
- `fortune_icon(level)` -> str

#### TableBuilder
- `add_column(name, style, justify)` -> None
- `add_row(*cells)` -> None
- `render()` -> str
- `print()` -> None

#### TerminalHelper
- `width`, `height` properties
- `divider(char, color)` -> str
- `centered(text)` -> str
- `clear_screen()` -> None

## Plugins Module (`today.plugins`)

#### BasePlugin
- `initialize()` -> None
- `execute(context)` -> dict
- `cleanup()` -> None

#### PluginManager
- `discover(plugin_paths)` -> None
- `register(plugin)` -> None
- `execute_all(context)` -> dict
- `list_plugins()` -> List[dict]
