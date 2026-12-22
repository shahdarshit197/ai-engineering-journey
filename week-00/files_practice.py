import json
from pathlib import Path 


def load_config(path: str | Path) -> dict[str, object]:
    return json.loads(Path(path).read_text(encoding="utf-8"))

def count_words(path: str | Path) -> int:
    return len(Path(path).read_text(encoding="utf-8").split())

def save_settings(path: str | Path, settings: dict[str, object]) -> None:
    settings_path = Path(path)
    settings_path.write_text(json.dumps(settings, indent=2), encoding="utf-8")

config_path =Path("config.json")
config = load_config(config_path)
print(config["model"], config["max_tokens"])

with Path("notes.txt").open("a", encoding="utf-8") as f:
    f.write("learning pathlib\n")

for line in Path("notes.txt").read_text(encoding="utf-8").splitlines():
    print(line)

print(count_words("notes.txt"))
save_settings("settings.json", {"theme": "dark", "font_size": 12})

try:
    Path("missing.json").read_text(encoding="utf-8")
except FileNotFoundError as exc:
    print(f"Handled: {exc}")



