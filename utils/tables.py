"""Table rendering utilities for structured display."""

from typing import Any, Dict, List, Optional

from rich.console import Console
from rich.table import Table


class TableBuilder:
    """Builds and renders formatted tables for terminal display."""

    def __init__(self, title: Optional[str] = None, width: Optional[int] = None):
        self.title = title
        self.columns: List[Dict[str, Any]] = []
        self.rows: List[List[str]] = []
        self.width = width

    def add_column(self, name: str, style: Optional[str] = None,
                   justify: str = "left") -> None:
        self.columns.append({"name": name, "style": style or "default", "justify": justify})

    def add_row(self, *cells: str) -> None:
        self.rows.append(list(cells))

    def add_separator(self) -> None:
        self.rows.append(["---"] * len(self.columns))

    def render(self) -> str:
        if not self.columns:
            return ""
        table = Table(title=self.title, width=self.width)
        for col in self.columns:
            table.add_column(col["name"], justify=col["justify"], style=col.get("style"))
        for row in self.rows:
            if all(c == "---" for c in row):
                continue
            table.add_row(*row)
        console = Console()
        with console.capture() as capture:
            console.print(table)
        return capture.get()

    def print(self) -> None:
        if not self.columns:
            return
        table = Table(title=self.title, width=self.width)
        for col in self.columns:
            table.add_column(col["name"], justify=col["justify"], style=col.get("style"))
        for row in self.rows:
            table.add_row(*row)
        Console().print(table)


def simple_table(data: List[List[str]], headers: Optional[List[str]] = None,
                 title: Optional[str] = None) -> str:
    builder = TableBuilder(title=title)
    if headers:
        for h in headers:
            builder.add_column(h)
    else:
        for i in range(len(data[0]) if data else 0):
            builder.add_column(f"Col {i+1}")
    for row in data:
        builder.add_row(*row)
    return builder.render()
