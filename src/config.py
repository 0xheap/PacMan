from .console import Console
from typing import Any, Dict
from dataclasses import dataclass, field
import json
import os


class ConfigError(Exception):
    pass


@dataclass
class ConfigData:
    highscore_filename: str = "highscores.json"
    lives: int = 3
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    level_max_time: int = 90

    levels: list = field(default_factory=lambda: [
        {"width": 21, "height": 17, "pacgum": 42, "seed": 42},
        {"width": 23, "height": 17, "pacgum": 48, "seed": None},
        {"width": 25, "height": 19, "pacgum": 54, "seed": None},
        {"width": 25, "height": 19, "pacgum": 55, "seed": None},
        {"width": 27, "height": 21, "pacgum": 60, "seed": None},
        {"width": 29, "height": 21, "pacgum": 66, "seed": None},
        {"width": 31, "height": 23, "pacgum": 72, "seed": None},
        {"width": 31, "height": 23, "pacgum": 73, "seed": None},
        {"width": 33, "height": 25, "pacgum": 78, "seed": None},
        {"width": 35, "height": 25, "pacgum": 84, "seed": None},
    ])


class ConfigParser:
    def __init__(self, console: Console, path: str) -> None:
        self.console = console
        self.config_data: ConfigData = self.load_config(path)

    @staticmethod
    def _strip_comments(content: list[str]) -> str:
        return '\n'.join([line.strip() for line in content
                          if not line.strip().startswith('#')])

    def _read(self, path: str) -> str:
        """Reads config file data content, handles file errors, and returns raw file data."""
        if not path.endswith(".json"):
            raise ConfigError(f"config file must have a .json extension: '{path}'")
        if not os.path.exists(path):
            raise ConfigError(f"config file not found: '{path}'")

        try:
            with open(path, encoding="utf-8") as config_file:
                content = config_file.readlines()
        except PermissionError as error:
            raise ConfigError(f"permission denied: '{path}'") from error
        except IsADirectoryError as error:
            raise ConfigError(f"expected a file but got a directory: '{path}'") from error
        except UnicodeDecodeError as error:
            raise ConfigError(f"config file is not valid UTF-8 text: '{path}'") from error
        except OSError as error:
            raise ConfigError(f"cannot read '{path}': {error}") from error

        return self._strip_comments(content)

    def load_config(self, path: str) -> ConfigData:
        """Turns raw data into JSON, handles json errors, and parses each part via special functions."""
        default = ConfigData()
        raw_data = self._read(path)

        try:
            data = json.loads(raw_data)
        except json.JSONDecodeError as error:
            raise ConfigError(
                f"malformed JSON configuration at line {error.lineno}: "
                f"{error.msg}"
            ) from error

        if not isinstance(data, dict):
            raise ConfigError("config file must contain a JSON object {}")

        return ConfigData(
            highscore_filename=self._parse_filename(data, default),
            lives=self._parse_int(data, 'lives', default.lives, min_val=1),
            points_per_pacgum=self._parse_int(data, 'points_per_pacgum', default.points_per_pacgum, min_val=0),
            points_per_super_pacgum=self._parse_int(data, 'points_per_super_pacgum', default.points_per_super_pacgum, min_val=0),
            points_per_ghost=self._parse_int(data, 'points_per_ghost', default.points_per_ghost, min_val=0),
            level_max_time=self._parse_int(data, 'level_max_time', default.level_max_time, min_val=10),
            levels=self._parse_levels(data, default.levels)
        )

    def _parse_filename(self, data: Dict[str, Any], default: ConfigData) -> str:
        file_name = data.get('highscore_filename', None)
        if not file_name or not isinstance(file_name, str) or not file_name.endswith('.json'):
            self.console.log(etype="warning",
                             msg=f"'highscore_filename' is invalid.\n => default {default.highscore_filename}")
            return default.highscore_filename
        return file_name

    def _parse_int(self, data: Dict[str, Any], key: str, default_val: int, min_val: int = 0) -> int:
        val = data.get(key, None)
        if not isinstance(val, int) or isinstance(val, bool) or val < min_val:
            self.console.log(etype="warning",
                             msg=f"'{key}' is invalid.\n => default {default_val}")
            return default_val
        return val

    def _parse_levels(self, data: Dict[str, Any], default_levels: list) -> list:
        levels = data.get('levels', data.get('level', None))
        if not isinstance(levels, list) or len(levels) == 0:
            self.console.log(etype="warning", msg="'levels' is missing or invalid.\n => default levels used")
            return default_levels

        parsed_levels = []
        for i, lvl in enumerate(levels):
            if not isinstance(lvl, dict):
                self.console.log(etype="warning", msg=f"level[{i}] is not an object.\n => skipping")
                continue
            
            width = lvl.get("width")
            height = lvl.get("height")
            pacgum = lvl.get("pacgum")
            seed = lvl.get("seed")

            if not isinstance(width, int) or width < 5:
                self.console.log(etype="warning", msg=f"level[{i}] 'width' is missing or invalid.\n => default width 21 used")
                width = 21
            if not isinstance(height, int) or height < 5:
                self.console.log(etype="warning", msg=f"level[{i}] 'height' is missing or invalid.\n => default height 17 used")
                height = 17
            if not isinstance(pacgum, int) or pacgum < 1:
                self.console.log(etype="warning", msg=f"level[{i}] 'pacgum' is missing or invalid.\n => default pacgum 42 used")
                pacgum = 42

            parsed_levels.append({
                "width": width,
                "height": height,
                "pacgum": pacgum,
                "seed": seed if isinstance(seed, int) else None
            })
            
        if not parsed_levels:
            self.console.log(etype="warning", msg="No valid levels found.\n => default levels used")
            return default_levels
            
        if parsed_levels[0]["seed"] is None:
            self.console.log(etype="warning", msg="First level missing a fixed seed.\n => default fixed seed '42' used for level 1")
            parsed_levels[0]["seed"] = 42
            
        return parsed_levels
