import os

TEXT = "My agent's confidence meter is load-bearing: I can't rely on it, but everything I've shipped since 2024 stands on it."

def main() -> None:
    out = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
    assert 1 <= len(TEXT) <= 200, "entry text must be 1-200 characters"
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)

main()
