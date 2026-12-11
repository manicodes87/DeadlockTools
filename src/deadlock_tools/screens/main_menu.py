from textual.screen import Screen
from textual.app import ComposeResult
from textual.containers import Grid, Vertical, Horizontal
from textual.widgets import Header, Footer, Button, Label, Static


class MainMenuScreen(Screen):

    CSS = """
    #menu-container {
        width: 70;
        max-width: 90%;
        height: auto;
        margin: 1 1;
        padding: 2;
        border: round $primary;
        align: center middle;
    }

    #menu-title {
        text-align: center;
        text-style: bold;
        color: $accent;
        margin-bottom: 1;
    }

    #menu-subtitle {
        text-align: center;
        color: $text-muted;
        margin-bottom: 2;
    }

    #menu-grid {
        grid-size: 2;
        grid-columns: 1fr 1fr;
        grid-gutter: 1 2;
        height: auto;
    }

    .menu-button {
        width: 1fr;
        height: 5;
        content-align: center middle;
    }

    #bottom-menu {
        margin-top: 2;
        height: 3;
    }

    #exit-button {
        width: 1fr;
    }
    """

    FEATURES = {
        "counter-finder": (
            "Counter Finder",
            "Find individual and shared counter items.",
        ),
        "build-advisor": (
            "Build Advisor",
            "Get item recommendations against enemy teams.",
        ),
        "hero-comparison": (
            "Hero Comparison",
            "Compare hero statistics and characteristics.",
        ),
        "item-explorer": ("Item Explorer", "Explore Deadlock items."),
        "settings": ("Settings", "Configure application preferences."),
    }

    def compose(self) -> ComposeResult:
        yield Header()

        with Vertical(id="menu-container"):
            yield Label("DEADLOCK TOOLS", id="menu-title")

            yield Label("Select a tool to get started", id="menu-subtitle")

            with Grid(id="menu-grid"):
                yield Button(
                    "Counter Finder",
                    id="counter-finder",
                    classes="menu-button",
                    variant="primary",
                )

                yield Button(
                    "Build Advisor",
                    id="build-advisor",
                    classes="menu-button",
                    variant="primary",
                )

                yield Button(
                    "Hero Comparison",
                    id="hero-comparison",
                    classes="menu-button",
                    variant="primary",
                )

                yield Button(
                    "Item Explorer",
                    id="item-explorer",
                    classes="menu-button",
                    variant="primary",
                )

            with Horizontal(id="bottom-menu"):
                yield Button("Settings", id="settings", variant="default")

                yield Button("Exit", id="exit-button", variant="error")

        yield Footer()

    def on_button_pressed(self, event: Button.Pressed):
        feature_id = event.button.id

        if feature_id == "exit-button":
            self.app.exit()
            return

        if feature_id not in self.FEATURES:
            return

        title, description = self.FEATURES[feature_id]

        # Import screens only when needed.
        if feature_id == "counter-finder":
            from deadlock_tools.screens.counter_finder import CounterFinderScreen

            self.app.push_screen(CounterFinderScreen())
            return

        self.app.push_screen(FeaturePlaceholderScreen(title, description))


class FeaturePlaceholderScreen(Screen):

    BINDINGS = [("escape", "go_back", "Back to menu")]

    def __init__(self, title: str, description: str):
        super().__init__()
        self.feature_title = title
        self.feature_description = description

    def compose(self) -> ComposeResult:
        yield Header()

        with Vertical(id="placeholder-container"):
            yield Label(self.feature_title, id="placeholder-title")

            yield Static(self.feature_description)

            yield Static("This feature hasn't been implemented yet.")

            yield Button("Back to Main Menu", id="back-button", variant="primary")

        yield Footer()

    CSS = """
    #placeholder-container {
        width: 65;
        max-width: 90%;
        height: auto;
        margin: 1 1;
        padding: 3;
        border: round $primary;
        align: center middle;
    }

    #placeholder-title {
        text-style: bold;
        color: $accent;
        margin-bottom: 2;
    }

    #back-button {
        margin-top: 2;
        width: 100%;
    }
    """

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "back-button":
            self.action_go_back()

    def action_go_back(self):
        self.app.pop_screen()
