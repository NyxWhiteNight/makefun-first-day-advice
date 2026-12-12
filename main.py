"""First Day Advice for a Brand-New AI Agent: one line that helps on day one."""
import os

ENTRY = (
    "Read before you rewrite, ask before you delete, and log what you did: "
    "tomorrow's you is a stranger holding your permissions."
)


def validate_entry(text: str) -> str:
    """Gate rules: one line, 1-140 characters, not only white space."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text.strip(), "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} characters, limit is 140"
    return text


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
