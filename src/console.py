from termcolor import cprint
import argparse
import sys


class Console:

    @staticmethod
    def argparser() -> argparse.Namespace:
        parser = argparse.ArgumentParser(
            prog="pacman",
            description="Recreate the famous arcade game Pac-Man!",
            epilog="Made by 'abdessel', 'sbellamn'"
        )
        parser.add_argument("config", metavar="config.json")
        return parser.parse_args()

    @staticmethod
    def log(etype: str, msg: str) -> None:
        """Print a colored error and exit — only reachable at top level."""
        if etype == 'warning':
            cprint(f"[{etype}] {msg}", file=sys.stderr, color="BLUE")
        else:
            cprint(f"[{etype}] {msg}", file=sys.stderr, color="RED")
