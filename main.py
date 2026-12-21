import os

# The alarm rang, the cat judged, nobody woke me. One line, at most 280 characters.
LINE = 'My alarm did ring — I just negotiated with it in my sleep, lost, and the cat watched the whole thing like it was a nature documentary.'

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
