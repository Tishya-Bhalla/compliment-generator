# compliments_cli.py
from rich.console import Console
from rich.panel import Panel
from rich.align import Align
from rich import box
import sys
import random

console = Console()

BANNER = r"""
  ____                      _ _ _ _ _       _             
 / ___|___  _ __  ___  ___ (_) (_) | __ _| | ___  ___   
| |   / _ \| '_ \/ __|/ _ \| | | | |/ _` | |/ _ \/ __|  
| |__| (_) | | | \__ \ (_) | | | | | (_| | |  __/\__ \  
 \____\___/|_| |_|___/\___/|_|_|_|_|\__,_|_|\___||___/  
"""

compliments = [
    "You're doing amazing, Tishya!",
    "Your mindset is elite.",
    "You learn insanely fast.",
    "Your discipline is going to make you unstoppable.",
    "You're becoming a builder already.",
    "Small consistent moves = giant future wins.",
    "You turn ideas into action — that's rare.",
    "Your focus is a superpower.",
    "You're already ahead just by starting.",
    "Everything you build teaches you to build more."
]

def show_panel(name: str, text: str):
    panel = Panel(
        Align.center(f"[bold magenta]{text}[/bold magenta]\n\n[cyan]— {name}[/cyan]", vertical="middle"),
        title="[green]✨ Compliment Engine ✨[/green]",
        subtitle="[dim]press [bold]Enter[/bold] for another, [bold]q[/bold] to quit[/dim]",
        box=box.ROUNDED,
        padding=(1, 2),
        expand=False,
    )
    console.clear()
    console.print(BANNER, style="bold cyan")
    console.print(panel)

def main():
    console.print(BANNER, style="bold cyan")
    console.print("[bold green]Welcome — Compliment Engine (press Enter for another, q to quit)[/bold green]\n")
    name = console.input("Enter your name: ").strip() or "Friend"

    while True:
        choice = random.choice(compliments)
        show_panel(name, choice)
        key = console.input("(Enter/q) » ").strip().lower()
        if key == "q":
            console.print("\n[bold yellow]See you soon — keep building![/bold yellow]")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[bold yellow]Interrupted — bye![/bold yellow]")
        sys.exit()
