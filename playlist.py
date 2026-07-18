import pygame
import time
from rich.console import Console
from rich.panel import Panel

console = Console()

pygame.mixer.init()

playlist = [
    {
        "name": "Maafi",
        "artist": "Pritam & Pedro",
        "file": "songs/Maafi_From_Pritam_And_Pedro.mp3"
    },
    {
        "name": "Jiya Dhadak Dhadak Jaye",
        "artist": "Rahat Fateh Ali Khan",
        "file": "songs/Jiya-Dhadak-Dhadak-Jaye-Slowed-And-Reverb-Rahat-Fateh-Ali-Khan-Nexus-.mp3"
    },
    {
        "name": "Tum Tak",
        "artist": "Unknown",
        "file": "songs/Tum Tak(Koshal World.Com).mp3"
    }
]

console.print(
    Panel(
        "[bold green]🎵 TUNEFLOW PLAYLIST[/bold green]",
        border_style="green"
    )
)

print("\n🎶 Available Songs:\n")

for i, song in enumerate(playlist, start=1):
    print(f"{i}. 🎵 {song['name']} - {song['artist']}")

choice = input("\n🎧 Choose a song number: ")

if choice in ["1", "2", "3"]:

    selected_song = playlist[int(choice) - 1]

    console.print(
        Panel(
            f"[bold green]▶ NOW PLAYING[/bold green]\n\n"
            f"🎵 Song: {selected_song['name']}\n"
            f"🎤 Artist: {selected_song['artist']}",
            border_style="cyan"
        )
    )

    try:
        pygame.mixer.music.load(selected_song["file"])
        pygame.mixer.music.play()

        print("\n🎶 Song is playing...\n")

        # Simple progress bar
        total_seconds = 180
        bar_length = 30
        start_time = time.time()

        while pygame.mixer.music.get_busy():

            elapsed = int(time.time() - start_time)

            progress = min(elapsed / total_seconds, 1)

            filled = int(bar_length * progress)

            bar = "█" * filled + "░" * (bar_length - filled)

            minutes = elapsed // 60
            seconds = elapsed % 60

            print(
                f"\r▶ {minutes:02d}:{seconds:02d} "
                f"[{bar}]",
                end="",
                flush=True
            )

            time.sleep(1)

        print("\n\n✨ Song finished! ✨")

    except pygame.error as error:
        print("\n❌ Song load nahi ho raha:")
        print(error)

else:
    print("\n❌ Invalid choice!")