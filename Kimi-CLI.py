import os
import sys
import subprocess
from groq import Groq
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.align import Align
from rich import box

console = Console()
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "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")
MODEL = "moonshotai/kimi-k2-instruct-0905"
client = Groq(api_key=GROQ_API_KEY)

def run_cmd(cmd):
    cmd = cmd.strip()
    if not cmd:
        console.print("[bold red]Error:[/bold red] Empty command.")
        return
    console.rule(f"[yellow]Executing CMD: {cmd}[/yellow]")
    try:
        process = subprocess.Popen(
            ["cmd.exe", "/c", cmd],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        for line in iter(process.stdout.readline, ""):
            if not line:
                break
            console.print(line.rstrip())
        process.wait()
    except Exception as e:
        console.print(f"[bold red]Execution Error:[/bold red] {e}")

def show_banner():
    console.clear()
    banner = Text()
    banner.append("\n   > KIMI\n", style="bold gradient(#ff00ff,#bb00ff,#3300ff)")
    panel = Panel(
        Align.center(banner),
        box=box.SQUARE,
        border_style="bright_black",
        padding=(1, 4),
        style="on rgb(15,15,20)",
    )
    console.print(panel)
    console.print(
        Align.center(
            Text(
                "Tips for getting started:\n"
                "1. Ask questions, chat, or run commands.\n"
                "2. Be specific for the best results.\n"
                "3. Type 'exit' to quit.\n",
                style="dim white",
            )
        )
    )

def kimi_cli():
    show_banner()
    history = [
        {
            "role": "system",
            "content": (
                "Talk to the user normally and focus on coding and chat. "
                "You also have an execute command mode. To enter this, "
                "wrap your CMD command output in curly braces like {dir}. "
                "Only wrap the command itself, no explanations. "
                "If you do that, it will be executed in a real Windows CMD terminal."
            ),
        }
    ]

    console.rule(style="bright_black")

    try:
        while True:
            user_input = console.input("[bold green]> [/bold green]").strip()
            if user_input.lower() in ["exit", "quit"]:
                console.print("\n[red]Goodbye.[/red]")
                break

            history.append({"role": "user", "content": user_input})

            thinking_panel = Panel(
                Align.center("Thinking...", vertical="middle"),
                style="dim cyan",
                border_style="cyan",
                box=box.MINIMAL,
            )
            console.print(thinking_panel)

            try:
                completion = client.chat.completions.create(
                    model=MODEL,
                    messages=history,
                )
            except Exception as e:
                console.print(f"[bold red]Groq API Error:[/bold red] {e}")
                continue

            reply = completion.choices[0].message.content.strip()
            history.append({"role": "assistant", "content": reply})

            reply_panel = Panel(
                Align.left(reply),
                title="[cyan]KIMI[/cyan]",
                border_style="bright_magenta",
                box=box.ROUNDED,
                padding=(1, 2),
                style="on rgb(20,20,30)",
            )
            console.print(reply_panel)
            console.print()

            if reply.startswith("{") and reply.endswith("}"):
                cmd = reply[1:-1].strip()
                run_cmd(cmd)
                console.print()

    except KeyboardInterrupt:
        console.print("\n[bold red]Stopped by user.[/bold red]")
        sys.exit(0)

if __name__ == "__main__":
    os.system("color")
    kimi_cli()
