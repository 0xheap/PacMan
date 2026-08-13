from .config import ConfigParser
from .console import Console
import sys


class PacMan:
    def __init__(self) -> None:
        self.console = Console()

        try:
            args = self.console.argparser()
            config_path = args.config
        except Exception as e:
            self.console.log("error", f"Failed to parse arguments: {e}")
            sys.exit(1)

        self.parser = ConfigParser(console=self.console, path=config_path)
        self.config = self.parser.config_data

    def run(self) -> None:
        ...
