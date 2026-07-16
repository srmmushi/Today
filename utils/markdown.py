"""Simple markdown rendering utilities for terminal output."""

import re

from colorama import Fore, Style


def render_markdown(text: str) -> None:
    lines = text.split("\n")
    in_code_block = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code_block = not in_code_block
            if in_code_block:
                print(f"{Fore.CYAN}{'─' * 40}{Style.RESET_ALL}")
            else:
                print(f"{Fore.CYAN}{'─' * 40}{Style.RESET_ALL}")
            continue
        if in_code_block:
            print(f"{Fore.GREEN}{line}{Style.RESET_ALL}")
            continue
        if stripped.startswith("# "):
            print(f"{Fore.CYAN}{Style.BRIGHT}{stripped[2:]}{Style.RESET_ALL}")
            print()
        elif stripped.startswith("## "):
            print(f"{Fore.LIGHTCYAN_EX}{stripped[3:]}{Style.RESET_ALL}")
        elif stripped.startswith("### "):
            print(f"{Fore.YELLOW}{stripped[4:]}{Style.RESET_ALL}")
        elif stripped.startswith("- ") or stripped.startswith("* "):
            print(f"  {Fore.WHITE}•{Style.RESET_ALL} {stripped[2:]}")
        elif stripped.startswith("> "):
            print(f"{Fore.LIGHTBLACK_EX}| {stripped[2:]}{Style.RESET_ALL}")
        elif re.match(r"^\d+\.\s", stripped):
            print(f"  {Fore.CYAN}{stripped}{Style.RESET_ALL}")
        else:
            print(line)


def strip_markdown(text: str) -> str:
    text = re.sub(r"#{1,6}\s+", "", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"\*(.+?)\*", r"\1", text)
    text = re.sub(r"`(.+?)`", r"\1", text)
    text = re.sub(r"\[(.+?)\]\(.+?\)", r"\1", text)
    text = re.sub(r"^[-*>]\s+", "", text, flags=re.MULTILINE)
    return text.strip()


def bold(text: str) -> str:
    return f"{Style.BRIGHT}{text}{Style.RESET_ALL}"


def italic(text: str) -> str:
    return f"{Style.DIM}{text}{Style.RESET_ALL}"


def link(text: str, url: str) -> str:
    return f"\x1b]8;;{url}\x1b\\{text}\x1b]8;;\x1b\\"
