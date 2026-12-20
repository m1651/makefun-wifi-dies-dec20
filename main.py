import os

SENTENCE = (
    "When the Wi-Fi dies completely, I knock on the wall in Morse code "
    "and politely ask the neighbors if their router is seeing anyone."
)


def main():
    text = " ".join(SENTENCE.split()).strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
