from rich.console import Console

console = Console()


def info(msg: str):
    console.log(f"[bold cyan]INFO[/]: {msg}")


def ok(msg: str):
    console.log(f"[bold green]OK[/]: {msg}")


def warn(msg: str):
    console.log(f"[bold yellow]WARN[/]: {msg}")


def err(msg: str):
    console.log(f"[bold red]ERR[/]: {msg}")
