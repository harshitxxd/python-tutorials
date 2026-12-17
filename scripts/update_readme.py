import ast
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
START_MARKER = "<!-- BEGIN GENERATED TUTORIAL INDEX -->"
END_MARKER = "<!-- END GENERATED TUTORIAL INDEX -->"


def main():
    readme = README.read_text(encoding="utf-8")
    start = readme.index(START_MARKER) + len(START_MARKER)
    end = readme.index(END_MARKER)
    if start >= end:
        raise ValueError("README tutorial index markers are out of order")

    rows = [
        "| File | Description | Topics |",
        "| --- | --- | --- |",
    ]
    for path in sorted(ROOT.glob("*.py")):
        source = path.read_text(encoding="utf-8")
        module = ast.parse(source, filename=path.name)
        docstring = ast.get_docstring(module)
        description = (
            docstring.splitlines()[0] if docstring else "Python tutorial example"
        )
        topics = re.findall(r"^\s*#\s+\d+\.\s+(.+?)\s*$", source, re.MULTILINE)
        topic_text = ", ".join(topics) if topics else "Supporting module"
        rows.append(
            f"| `{path.name}` | {escape_table(description)} | "
            f"{escape_table(topic_text)} |"
        )

    generated = "\n\n" + "\n".join(rows) + "\n\n"
    updated = readme[:start] + generated + readme[end:]
    if updated != readme:
        README.write_text(updated, encoding="utf-8")


def escape_table(value):
    return value.replace("|", r"\|").replace("\n", " ")


if __name__ == "__main__":
    main()
