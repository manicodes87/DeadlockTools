from textual.app import App
from deadlock_tools.screens.main_menu import MainMenuScreen


class DeadlockToolsApp(App):

    TITLE = "Deadlock Tools"
    SUB_TITLE = "A collection of Deadlock utilities"

    CSS = """
    Screen {
        background: $surface;
        align: center middle;
    }
    """

    def on_mount(self):
        self.push_screen(MainMenuScreen())
