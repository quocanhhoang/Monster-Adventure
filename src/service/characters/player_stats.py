import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class PlayerStats:
    hp: int = 100
    max_hp: int = 100
    mp: int = 100
    max_mp: int = 100
    exp: int = 0
    exp_to_next: int = 100

    def __post_init__(self):
        self.max_hp = max(1, self._integer(self.max_hp, 100))
        self.max_mp = max(1, self._integer(self.max_mp, 100))
        self.exp_to_next = max(1, self._integer(self.exp_to_next, 100))
        self.hp = min(self.max_hp, max(0, self._integer(self.hp, 100)))
        self.mp = min(self.max_mp, max(0, self._integer(self.mp, 100)))
        self.exp = max(0, self._integer(self.exp, 0))

    @staticmethod
    def _integer(value, fallback):
        try:
            return int(value)
        except (TypeError, ValueError):
            return fallback

    def to_dict(self):
        return {name: getattr(self, name) for name in (
            "hp", "max_hp", "mp", "max_mp", "exp", "exp_to_next"
        )}

    @classmethod
    def from_dict(cls, data):
        return cls(**data) if isinstance(data, dict) else cls()

    def save(self, path: Path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        temp_path = path.with_suffix(path.suffix + ".tmp")
        temp_path.write_text(json.dumps(self.to_dict(), indent=2), encoding="utf-8")
        temp_path.replace(path)

    @classmethod
    def load(cls, path: Path):
        try:
            return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))
        except (OSError, ValueError, TypeError, json.JSONDecodeError):
            return cls()
