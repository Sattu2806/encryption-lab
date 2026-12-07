"""Tiny presentation helpers so every experiment looks the same on camera.

Set LAB_PAUSE=1 (or run `python lab.py --pause`) to stop before each step
and wait for Enter -- handy for pacing a screen recording.
"""

import os
import time

from rich.console import Console
from rich.panel import Panel

console = Console(highlight=False)
PAUSE = os.environ.get("LAB_PAUSE") == "1"


def pause():
    if PAUSE:
        console.input("")


def title(text, subtitle=""):
    console.print()
    console.print(Panel.fit(
        f"[bold white]{text}[/]" + (f"\n[dim]{subtitle}[/]" if subtitle else ""),
        border_style="cyan",
        padding=(1, 4),
    ))


def step(text):
    pause()                     # in pause mode the Enter already adds a blank line
    console.print(("" if PAUSE else "\n") + f"[bold cyan]▶ {text}[/]")


def show(label, value, style="bold"):
    console.print(f"  [dim]{label:<24}[/] [{style}]{value}[/]")


def say(text):
    console.print(f"  [italic yellow]{text}[/]")


def good(text):
    console.print(f"  [bold green]✔ {text}[/]")


def bad(text):
    console.print(f"  [bold red]✘ {text}[/]")


def beat(seconds=0.6):
    """A short dramatic pause between reveals (skipped in pause mode)."""
    if not PAUSE:
        time.sleep(seconds)


def human_time(seconds):
    """Turn a number of seconds into something a viewer can feel."""
    units = [
        ("seconds", 60), ("minutes", 60), ("hours", 24),
        ("days", 365.25), ("years", None),
    ]
    value = seconds
    for name, size in units:
        if size is None or value < size:
            break
        value /= size
    if name == "years" and value >= 1e6:
        universes = value / 13.8e9
        if universes >= 1:
            return f"{value:.2e} years  (≈ {universes:.1e} × the age of the universe)"
        return f"{value:.2e} years"
    return f"{value:,.1f} {name}"
