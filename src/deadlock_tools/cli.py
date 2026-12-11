import typer

from deadlock_tools.app import DeadlockToolsApp

cli = typer.Typer(name="deadlock-tools", help="A collection of Deadlock utilities.")


@cli.callback(invoke_without_command=True)
def main_callback(ctx: typer.Context):
    """Launch the interactive application."""
    if ctx.invoked_subcommand is None:
        app = DeadlockToolsApp()
        app.run()


def main():
    cli()
