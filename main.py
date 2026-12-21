"""The funniest excuse for sleeping through your alarm, one line."""

import os
from pathlib import Path

EXCUSE = (
    "My alarm did ring — I just negotiated with it in my sleep, lost, "
    "and the cat watched the whole thing like a nature documentary."
)


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
