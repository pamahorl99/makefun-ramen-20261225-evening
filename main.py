import os

ENTRY = (
    "Fry 100g pork, garlic, ginger, 1 tbsp chilli-bean paste; "
    "simmer 10 min in 700ml chicken stock, 2 tbsp tahini, soy, "
    "Sichuan pepper; boil fresh noodles 2 min; top bok choy, "
    "peanuts, jammy 6½-min egg."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    # The grader provides /output; fall back to ./output for local runs.
    for out_dir in ("/output", "output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return
        except OSError:
            continue
    raise OSError("no writable output directory")


if __name__ == "__main__":
    main()
