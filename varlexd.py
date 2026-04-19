import time
import random
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
from rich.table import Table
from rich.panel import Panel

console = Console()

# 1. THE LOGO
logo = """
[bold cyan]
__      __        _              _____  
\ \    / /       | |            |  __ \ 
 \ \  / /_ _ _ __| | _____  ____| |  | |
  \ \/ / _` | '__| |/ _ \ \/ / _` |  | |
   \  / (_| | |  | |  __/>  < (_| |__| |
    \/ \__,_|_|  |_|\___/_/\_\__,______/ 
[/bold cyan]
[bold green]>>> SYSTEM INITIALIZING...[/bold green]
"""
console.print(logo)

# 2. THE SYSTEM CHECK (High-Speed)
with Progress(
    SpinnerColumn(),
    TextColumn("[progress.description]{task.description}"),
    BarColumn(),
    TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
) as progress:
    t1 = progress.add_task("[cyan]Connecting to Gateway...", total=100)
    t2 = progress.add_task("[magenta]Syncing Database...", total=100)
    t3 = progress.add_task("[yellow]Loading Commands...", total=100)

    while not progress.finished:
        progress.update(t1, advance=random.uniform(0.5, 2.5))
        progress.update(t2, advance=random.uniform(0.3, 1.8))
        progress.update(t3, advance=random.uniform(0.8, 3.2))
        time.sleep(0.05)

# 3. THE FINAL STATUS TABLE
table = Table(title="[bold white]Bot Configuration Matrix[/bold white]", border_style="bright_black")
table.add_column("Module", style="cyan")
table.add_column("Status", justify="center", style="bold green")
table.add_column("Latency", justify="right", style="dim")

table.add_row("Discord API", "CONNECTED", "24ms")
table.add_row("Bot Token", "READY", "142ms")
table.add_row("Shard #001", "STABLE", "N/A")
table.add_row("Walexdbotcontrol.eu.org", "SYNCED", "12ms")

console.print(table)
console.print(Panel("[bold green]SUCCESS: BOT IS ONLINE [/bold green]", expand=False))