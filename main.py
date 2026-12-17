import os

# Candidates considered in-session:
# - "Sorry I'm late — my alarm and I negotiated, and somehow we both lost."
# - "My cat sat on my keys, then demanded a performance review before moving."
# - "I left early, but my elevator stopped at every floor to collect witnesses."
# - "Traffic was fine; my snooze button formed a union and won five minutes."
# Winner below: relatable, sayable to a boss, punchline in the last words.
LINE = "Sorry I'm late — my snooze button made me an offer, and I accepted its terms and conditions."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
