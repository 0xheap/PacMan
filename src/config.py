
from .console import Console
from typing import Any, Dict
from dataclasses import dataclass, field
import json
import os


class ConfigError(Exception):
    ...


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
		self.config_data: ConfigData = self.set_config(path)

	def set_config(self, path) -> None:
		default = ConfigData()
		data = self._read_file(path)

		return ConfigData(
		    highscore_filename=self._filename(data, default)

		)

	@staticmethod
	def _read_file(path: str) -> Dict[str, Any]:
		if not path.endswith(".json"):
			raise ConfigError(
				f"config file must have a .json extension: '{path}'"
			)
		if not os.path.exists(path):
			raise ConfigError(f"config file not found: '{path}'")
	
		try:
			with open(path, encoding="utf-8") as config_file:
				content = config_file.readlines()
		except PermissionError as error:
			raise ConfigError(f"permission denied: '{path}'") from error
		except IsADirectoryError as error:
			raise ConfigError(
				f"expected a file but got a directory: '{path}'"
			) from error
		except UnicodeDecodeError as error:
			raise ConfigError(
				f"config file is not valid UTF-8 text: '{path}'"
			) from error
		except OSError as error:
			raise ConfigError(f"cannot read '{path}': {error}") from error
	
		content = ConfigParser._strip_comments(content)
		print(content)
		try:
			data = json.loads(content)
		except json.JSONDecodeError as error:
			raise ConfigError(
				f"malformed JSON configuration at line {error.lineno}: "
				f"{error.msg}"
			) from error
	
		if not isinstance(data, dict):
			raise ConfigError("config file must contain a JSON object {}")
		return data

	@staticmethod
	def _strip_comments(content: str) -> str:
		return '\n'.join([line.strip() for line in content
						  if not line.strip().startswith('#')])

	def _filename(self, data: Dict[str, Any], default: ConfigData) -> str:
		file_name = data.get('highscore_filename', None)
		if not file_name or not file_name.endswith('.json'):
		    self.console.log(etype="warning",
						     msg=f"'highscore_filename' is invalid.\n => default {default.highscore_filename}")
		    return default.highscore_filename
		return file_name
