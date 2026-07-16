#!/usr/bin/env python3
"""
Today — A beautiful CLI tool for your daily information.
All features are powered by self-developed .today plugins.
"""

import io
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from cli.parser import parse_arguments
from config.loader import ConfigLoader
from plugins.loader import PluginLoader
from utils.colors import ColorPrinter


def main() -> int:
    try:
        args = parse_arguments()
        config = ConfigLoader().load(args.config)

        # Initialize i18n
        lang = getattr(args, 'language', None) or config.get("today", {}).get("language", {}).get("lang", "en")
        from utils.i18n import set_i18n
        set_i18n(lang)

        ctx = PluginLoader(config, args)
        ctx.load_all()

        from cli.commands import CommandDispatcher
        dispatcher = CommandDispatcher(args, config)
        result = dispatcher.dispatch()
        if result is not None:
            return result

        plugin_ctx = ctx.create_context()
        output = ctx.render_all(plugin_ctx)
        if output:
            print(output)
        return 0

    except KeyboardInterrupt:
        print()
        ColorPrinter.info("Goodbye!")
        return 0
    except Exception as e:
        ColorPrinter.error(f"Unexpected error: {e}")
        if hasattr(args, 'verbose') and args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
