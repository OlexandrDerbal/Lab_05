import argparse
from pathlib import Path

from .config import load_config
from .exceptions import ImportAppError
from .logging_config import open_log
from .models import Stats
from .services import process


def run(path: Path) -> int:
    stats = Stats()
    try:
        cfg = load_config(path)
        with open_log(cfg) as log:
            try:
                process(cfg, stats, log)
            except (ImportAppError, OSError):
                log.exception("Імпорт зупинено")
                raise
            else:
                log.info("Експорт завершено: %s", cfg.target.name)
            finally:
                log.info("%s", stats)
    except (ImportAppError, OSError) as error:
        print(f"Помилка: {error}")
        print(stats)
        return 1
    print("Готово:", cfg.target.name)
    print(stats)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Імпорт каталогу")
    parser.add_argument("config", type=Path, nargs="?", default=Path("config.yaml"))
    return run(parser.parse_args().config)


if __name__ == "__main__":
    raise SystemExit(main())
