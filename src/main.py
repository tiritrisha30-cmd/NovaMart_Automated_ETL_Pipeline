import argparse
from src.monitoring.run_logger import load_config
from src.pipeline import run_pipeline

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--batch", required=True)
    p.add_argument("--config", default="config/config.json")
    a = p.parse_args()
    run_pipeline(load_config(a.config), a.batch)

if __name__ == "__main__":
    main()