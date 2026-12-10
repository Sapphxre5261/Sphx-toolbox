from pathlib import Path
import tomllib

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR.parent / "config.toml"


def load_config(path: Path = CONFIG_PATH) -> dict:
    with path.open("rb") as f:
        return tomllib.load(f)


config = load_config()

CHECK_ADMIN: str = config["app"]["check_admin"]
CHECK_SYSTEM: str = config["app"]["check_system"]
DEBUG: str = config["app"]["debug"]
APP_VERSION: str = config["app"]["version"]