import os

TITLE = "Ransom in Snooze Buttons"
LINE = (
    "I didn't make you late; I held your head hostage until "
    "your dreams paid the ransom in snooze buttons."
)


def check(text):
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    assert text.strip() == text
    return text


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(check(LINE))
    print(len(LINE), "chars")


if __name__ == "__main__":
    main()
