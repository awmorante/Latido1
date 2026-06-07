import json
import time
from datetime import datetime

from orchestrator import run


CONFIG_FILE = "config.json"


def load_config():

    with open(
        CONFIG_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def write_log(text):

    today = datetime.now().strftime(
        "%Y-%m-%d"
    )

    logfile = f"logs/{today}.log"

    with open(
        logfile,
        "a",
        encoding="utf-8"
    ) as f:

        f.write(
            f"{datetime.now()} | {text}\n"
        )


def main():

    print("Núcleo Vivo iniciado")

    while True:

        config = load_config()

        heartbeat = config[
            "heartbeat_seconds"
        ]

        write_log(
            "Heartbeat activado"
        )

        result = run()

        write_log(result)

        print(result)

        time.sleep(heartbeat)


if __name__ == "__main__":
    main()