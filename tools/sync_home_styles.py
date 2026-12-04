"""Keep the homepage's first-paint styles identical to the shared stylesheet."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "index.html"
START = '<style id="homepage-styles">\n'
END = "</style>"


def main():
    html = PAGE.read_text(encoding="utf-8")
    css = (ROOT / "styles.css").read_text(encoding="utf-8")
    if html.count(START) != 1 or "</style" in css.lower() or not css.endswith("\n"):
        raise SystemExit("Cannot safely sync the homepage stylesheet.")
    before, rest = html.split(START, 1)
    if END not in rest:
        raise SystemExit("Homepage style closing tag not found.")
    _, after = rest.split(END, 1)
    updated = before + START + css + END + after
    if updated != html:
        PAGE.write_text(updated, encoding="utf-8")
        print("Updated the homepage's inline stylesheet.")
    else:
        print("The homepage's inline stylesheet is already up to date.")


if __name__ == "__main__":
    main()
