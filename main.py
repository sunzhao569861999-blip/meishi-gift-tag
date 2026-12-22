# The strangest Christmas gift tag, one line.
import os

# Revised: added "batteries not included" for a second punchline, still under 120 chars.
LINE = "To: Future You. From: Past You, who swore this was a great idea. No refunds, batteries not included."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
