from typing import Any, Dict
import json

class ConfigError(Exception):
	...

class ConfigParser:
	def __init__(self) -> None:
		...
	
	@staticmethod
	def read_config(path: str) -> Dict[str, Any]:
		...
	
