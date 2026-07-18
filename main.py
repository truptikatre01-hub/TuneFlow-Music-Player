import pygame
import time
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, BarColumn, TextColumn, TimeElapsedColumn
from rich.align import Align

console = Console()

# Initialize pygame
pygame.mixer.init()

song_path = "songs/Maafi_From_Pritam_And_Pedro.mp3"

# Load song
pygame.mixer.music.load(song_path)

# Project Header
console.clear()

console.print(
    Panel(
        Align.center(
            "[bold green]🎵 TUNEFLOW PLAYER[/bold green]\n"
            "[dim]Your Personal Terminal Music Player[/dim]"
        ),
        border_style="green",
        padding=(1, 4)
    )
)

console.print()

# Song Information
console.print(
    Panel(
        "[bold cyan]🎧 NOW PLAYING[/bold cyan]\n\n"
        "[bold white]🎵 Song   :[/bold white] Maafi\n"
        "[bold white]🎤 Artist :[/bold white] Pritam & Pedro\n\n"
        "[dim]Enjoy your music 🎶[/dim]",
        title="Current Track",
        border_style="cyan"
    )
)

console.print()

# Start song
pygame.mixer.music.play()

# Demo duration
total_seconds = 180

# Progress bar
with Progress(
    TextColumn("[bold green]▶ Playing[/bold green]"),
    BarColumn(),
    TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
    TimeElapsedColumn(),
) as progress:

    task = progress.add_task("Playing", total=total_seconds)

    while pygame.mixer.music.get_busy():

        elapsed = pygame.mixer.music.get_pos() // 1000

        if elapsed < 0:
            elapsed = 0

        progress.update(task, completed=elapsed)

        time.sleep(1)

console.print()
console.print(
    Panel(
        "[bold green]✨ Song Finished! ✨[/bold green]",
        border_style="green"
    )
)