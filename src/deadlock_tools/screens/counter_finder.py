from textual.screen import Screen
from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Header, Footer, Label, Button


from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical, VerticalScroll, Grid
from textual.widgets import Header, Footer, Button, Label, Static
from textual import on

from rich.panel import Panel
from rich.text import Text

from deadlock_tools.core.data_loader import load_data
from deadlock_tools.core.counter_engine import get_hero_items, get_shared_items


class CounterFinderScreen(Screen):

    BINDINGS = [("escape", "go_back", "Back to menu")]
    TITLE = "Deadlock Counter Finder"
    SUB_TITLE = "Select heroes to find counter items"

    def __init__(self):
        super().__init__()

        self.data = load_data()
        self.heroes = list(self.data.keys())
        self.selected_heroes = set()

    def compose(self) -> ComposeResult:
        yield Header()

        with Horizontal(id="main"):

            # LEFT: Hero selection
            with Vertical(id="selector"):
                yield Label("[bold]Select Heroes[/bold]")

                with VerticalScroll(id="hero-scroll"):
                    with Grid(id="hero-grid"):
                        for index, hero in enumerate(self.heroes):
                            yield Button(
                                hero, id=f"hero-{index}", classes="hero-button"
                            )

                yield Label("Selected: 0", id="selection-count")

                yield Button("Analyze Selection", id="analyze", variant="success")

            # RIGHT: Results
            with Vertical(id="results-panel"):
                yield Label("[bold]Analysis Results[/bold]")

                with VerticalScroll(id="results-scroll"):
                    yield Static(
                        "Select some heroes and press Analyze Selection.",
                        id="results-placeholder",
                    )

        yield Footer()

    CSS = """
    #counter-container {
        width: 65;
        max-width: 90%;
        height: auto;
        margin: 1 1;
        padding: 3;
        border: round $primary;
        align: center middle;
    }

    #counter-title {
        text-style: bold;
        color: $accent;
        margin-bottom: 2;
    }

    #back-button {
        margin-top: 2;
        width: 100%;
    }
        Screen {
        background: $surface;
    }

    #main {
        height: 1fr;
    }

    #selector {
        width: 42%;
        min-width: 32;
        border: round $primary;
        padding: 1;
    }

    #results-panel {
        width: 1fr;
        border: round $primary;
        padding: 1;
    }

    #hero-scroll {
        height: 1fr;
        margin-top: 1;
        margin-bottom: 1;
    }

    #hero-grid {
        grid-size: 4;
        grid-columns: 1fr 1fr 1fr 1fr;
        grid-gutter: 1 1;
        height: auto;
    }

    .hero-button {
        width: 1fr;
        height: 3;
        min-width: 1;
        content-align: center middle;
        padding: 0;
    }

    .hero-button.selected {
        background: $success;
        color: $text;
        text-style: bold;
    }

    #selection-count {
        height: 2;
        color: $text-muted;
        content-align: center middle;
    }

    #analyze {
        width: 100%;
        margin-top: 1;
    }

    #results-scroll {
        height: 1fr;
        margin-top: 1;
    }

    .result-card {
        margin-bottom: 1;
        height: auto;
    }

    #results-placeholder {
        color: $text-muted;
        content-align: center middle;
        height: 100%;
    }
    """

    def on_mount(self):
        self.title = "Deadlock Counter Finder"

    def action_go_back(self):
        self.app.pop_screen()

    @on(Button.Pressed)
    async def handle_button(self, event: Button.Pressed):
        button_id = event.button.id

        if button_id == "analyze":
            await self.analyze_selection()
            return

        if button_id == "back-button":
            self.action_go_back()

        if not button_id or not button_id.startswith("hero-"):
            return

        try:
            index = int(button_id.split("-")[1])
            hero = self.heroes[index]
        except ValueError, IndexError:
            return

        # Toggle hero selection
        if hero in self.selected_heroes:
            self.selected_heroes.remove(hero)
            event.button.remove_class("selected")
        else:
            self.selected_heroes.add(hero)
            event.button.add_class("selected")

        # Update selected count
        self.query_one("#selection-count", Label).update(
            f"Selected: {len(self.selected_heroes)}"
        )

    def build_hero_panel(self, hero):
        """Build the individual counter panel for a hero."""
        info = self.data[hero]
        items = get_hero_items(hero, self.data)

        content = Text()

        content.append("Highly Recommended\n", style="bold green")

        if items["highly_recommended"]:
            for item in items["highly_recommended"]:
                content.append(f"  • {item}\n")
        else:
            content.append("  None listed\n", style="dim")

        content.append("\nGenerally Useful\n", style="bold cyan")

        if items["generally_useful"]:
            for item in items["generally_useful"]:
                content.append(f"  • {item}\n")
        else:
            content.append("  None listed\n", style="dim")

        status = info.get("status", "unknown")

        if status != "retrieved":
            content.append(f"\nData status: {status}", style="bold yellow")

        return Panel(
            content, title=f"[bold]{hero}[/bold]", border_style="blue", expand=True
        )

    def build_shared_panel(self, min_shared):
        """Build a panel for items shared by N or more heroes."""
        shared_items = get_shared_items(min_shared, self.selected_heroes, self.data)

        content = Text()

        if not shared_items:
            content.append("No shared counter items found.", style="dim")
        else:
            for entry in shared_items:
                item = entry["item"]
                count = entry["count"]
                heroes = entry["heroes"]

                content.append(f"{item} ", style="bold cyan")
                content.append(f"({count} heroes)\n", style="bold green")

                for hero in heroes:
                    content.append(f"  • {hero}\n")

                content.append("\n")

        return Panel(
            content,
            title=f"[bold yellow]Shared by {min_shared}+ heroes[/bold yellow]",
            border_style="yellow",
            expand=True,
        )

    async def analyze_selection(self):
        """Generate all result panels."""
        if not self.selected_heroes:
            self.notify("Select at least one hero first.", severity="warning")
            return

        results = self.query_one("#results-scroll")

        # Remove previous results
        await results.remove_children()

        selected = sorted(self.selected_heroes)

        # First box: Individual hero counters
        individual_content = Text()

        individual_content.append(
            f"Analyzing {len(selected)} selected heroes.\n", style="bold green"
        )

        await results.mount(
            Static(
                Panel(
                    individual_content,
                    title="[bold]Selected Heroes[/bold]",
                    border_style="green",
                    expand=True,
                ),
                classes="result-card",
            )
        )

        for hero in selected:
            await results.mount(
                Static(self.build_hero_panel(hero), classes="result-card")
            )

        # Remaining boxes: Shared counter items
        panel = self.build_shared_panel(2)

        await results.mount(Static(panel, classes="result-card"))

        self.notify(
            f"Analysis complete for {len(selected)} heroes.", severity="information"
        )
