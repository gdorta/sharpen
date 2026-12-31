#!/usr/bin/env python3
"""Build the installable skill from the template and the current guidance.

Writes the built skill into the plugin folder, and sharpen.zip. It carries a copy of the
guidance so it still works when it cannot reach the web. It also refreshes the
list of supported models in README.md, so the two never disagree.
"""
import pathlib
import re
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "skill" / "SKILL.template.md"
GUIDANCE = ROOT / "guidance" / "guidance.md"
OUT = ROOT / "plugins" / "sharpen" / "skills" / "sharpen" / "SKILL.md"
ZIP = ROOT / "sharpen.zip"
MARKER = "{{GUIDANCE}}"
README = ROOT / "README.md"
LABS = [("Anthropic", "## Claude models", "Claude "), ("OpenAI", "## OpenAI models", "")]


def render(guidance_text):
    template = TEMPLATE.read_text()
    if template.count(MARKER) != 1:
        raise SystemExit("the template needs exactly one {{GUIDANCE}} marker")
    # Push the guidance headings down one level so they sit inside the skill.
    lines = [("#" + line) if line.startswith("#") else line
             for line in guidance_text.strip().splitlines()]
    return template.replace(MARKER, "\n".join(lines))


def model_table(guidance_text):
    """List each model section in the guidance with its opening line."""
    rows = ["| Lab | Model | What it is for |", "|---|---|---|"]
    for lab, heading, prefix in LABS:
        part = guidance_text.split("\n" + heading + "\n", 1)[1].split("\n## ", 1)[0]
        for name, first in re.findall(r"(?m)^### (.+)\n+([^\n]+)", part):
            first = "" if first.startswith("-") else first.replace("|", "/")
            rows.append(f"| {lab} | {prefix}{name.strip()} | {first} |")
    return "\n".join(rows)


def update_readme(guidance_text):
    text = README.read_text()
    new, count = re.subn(r"(<!-- models:start -->\n).*?(<!-- models:end -->)",
                         lambda m: m.group(1) + model_table(guidance_text) + "\n" + m.group(2),
                         text, flags=re.S)
    if count != 1:
        raise SystemExit("README.md needs one models:start and models:end pair")
    README.write_text(new)


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(render(GUIDANCE.read_text()))
    update_readme(GUIDANCE.read_text())
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as archive:
        info = zipfile.ZipInfo("sharpen/SKILL.md", date_time=(2026, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        archive.writestr(info, OUT.read_text())
    print(f"built {OUT.relative_to(ROOT)} and {ZIP.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
