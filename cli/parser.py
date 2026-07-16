"""Command-line argument parsing using argparse."""

import argparse
import sys
from typing import Optional

from config.defaults import DEFAULT_FONT
from cli.arguments import ArgumentDefinitions


def build_parser() -> argparse.ArgumentParser:
    """Construct the argument parser with all defined arguments."""
    parser = argparse.ArgumentParser(
        prog="today",
        description="Today - A beautiful CLI tool for your daily information",
        epilog="Example: today --month 12 --year 2025 --font big",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    definitions = ArgumentDefinitions()
    all_args = definitions.get_definitions()

    used_short = set()
    for arg_def in all_args:
        name = arg_def["name"]
        short = arg_def.get("short")
        kwargs = {}

        if "action" in arg_def:
            kwargs["action"] = arg_def["action"]
        if "type" in arg_def:
            kwargs["type"] = arg_def["type"]
        if "default" in arg_def:
            kwargs["default"] = arg_def["default"]
        if "help" in arg_def:
            kwargs["help"] = arg_def["help"]
        if "choices" in arg_def:
            kwargs["choices"] = arg_def["choices"]

        if short and short not in used_short:
            used_short.add(short)
            parser.add_argument(short, name, **kwargs)
        else:
            parser.add_argument(name, **kwargs)

    return parser


def parse_arguments(args: Optional[list] = None) -> argparse.Namespace:
    """Parse command-line arguments and return namespace."""
    parser = build_parser()
    if args is None:
        args = sys.argv[1:]
    parsed = parser.parse_args(args)
    if parsed.font is None and hasattr(parsed, 'ascii_font') and parsed.ascii_font is not None:
        parsed.font = parsed.ascii_font
    if parsed.no_emoji and not parsed.no_icons:
        parsed.no_icons = True
    if parsed.no_icons and not parsed.no_emoji:
        parsed.no_emoji = True
    return parsed
