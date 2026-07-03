import asyncio
import sys
from app.agent.agent import job_agent
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.text import Text

console = Console()

def print_banner():
    banner_text = Text()
    banner_text.append("=== AI Job Search Agent ===\n", style="bold cyan")
    banner_text.append("Powered by OpenAI SDK & JobSpy MCP Server", style="italic dim")
    
    panel = Panel(
        banner_text,
        border_style="cyan",
        expand=False,
        title="[bold white]JobSpy MCP[/bold white]",
        subtitle="[dim]Type 'exit' or 'quit' to end session[/dim]"
    )
    console.print(panel)
    console.print()

async def run_query(query: str):
    """
    Run a single job agent query with a nice loading spinner.
    """
    try:
        with console.status("[bold cyan]Querying JobSpy MCP Server and thinking...[/bold cyan]"):
            response = await job_agent.run(query)
        
        console.print()
        console.print(Panel(Markdown(response), title="[bold green]Response[/bold green]", border_style="green"))
        console.print()
    except Exception as e:
        console.print(f"[bold red]Error running query:[/bold red] {e}")

async def interactive_loop():
    print_banner()
    console.print("[bold yellow]Interactive Mode Activated.[/bold yellow]")
    console.print("Ask me anything about job hunting, or to find specific roles!")
    console.print()
    
    while True:
        try:
            user_input = console.input("[bold blue]You >> [/bold blue]").strip()
            if not user_input:
                continue
            
            if user_input.lower() in ["exit", "quit", "q"]:
                console.print("[bold yellow]Goodbye![/bold yellow]")
                break
                
            await run_query(user_input)
            
        except (KeyboardInterrupt, EOFError):
            console.print("\n[bold yellow]Goodbye![/bold yellow]")
            break

async def main():
    # If query args are passed, execute them directly
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        await run_query(query)
    else:
        # Otherwise start interactive CLI
        await interactive_loop()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
