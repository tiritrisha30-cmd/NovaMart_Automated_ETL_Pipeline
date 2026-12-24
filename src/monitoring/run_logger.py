import json
import logging
import uuid
from datetime import datetime
from pathlib import Path

def generate_run_id(batch_name: str) -> str:
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{batch_name}_{ts}_{uuid.uuid4().hex[:6]}"

def get_logger(run_id: str, logs_dir: str = "logs") -> logging.Logger:
    Path(logs_dir).mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger(f"novamart.{run_id}")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    fh = logging.FileHandler(Path(logs_dir) / f"{run_id}.log", encoding="utf-8")
    fh.setFormatter(fmt)
    ch = logging.StreamHandler()
    ch.setFormatter(fmt)
    logger.addHandler(fh)
    logger.addHandler(ch)
    return logger

def load_config(config_path: str = "config/config.json") -> dict:
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)
