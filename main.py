import os

LINE = "He keeps a watering can by the sink as decoration. I keep dying as decoration."

def main():
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
