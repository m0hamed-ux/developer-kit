"""Report collaboration permissions. This helper never edits or intercepts tools."""

import argparse
import json
from pathlib import Path
import re
import tomllib


DELEGATED = {
    "strict": (),
    "collaborative": ("green", "existing_behavior"),
    "autonomous": ("green", "existing_behavior", "select_group", "accept_group"),
}


def project_mode(root):
    config = root / ".codex/developer-kit.toml"
    try:
        with config.open("rb") as stream:
            settings = tomllib.load(stream).get("collaboration", {})
    except FileNotFoundError:
        return None
    if not isinstance(settings, dict) or settings.keys() - {"mode"}:
        raise ValueError("Expected [collaboration] with only a mode setting.")
    if "mode" in settings and (not isinstance(settings["mode"], str)
                               or settings["mode"] not in DELEGATED):
        raise ValueError("Invalid project mode. Choose strict, collaborative or autonomous.")
    return settings.get("mode")


def plan_lines(text):
    """Ignore examples and diagrams when locating active settings."""
    fence = None
    for line in text.splitlines():
        if fence:
            if re.fullmatch(fence + fence[0] + r"*\s*", line.lstrip()):
                fence = None
        elif match := re.match(r"\s*(`{3,}|~{3,})", line):
            fence = match[1]
        else:
            yield line
    if fence:
        raise ValueError("Unclosed code fence in feature plan.")


def feature_mode(root, feature):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", feature):
        raise ValueError("Expected a feature slug.")
    folder = root / "docs/features"
    plans = [p for p in (folder / f"{feature}.md", folder / feature / "plan.md")
             if p.is_file()]
    if len(plans) != 1 or not plans[0].resolve().is_relative_to(root):
        raise ValueError(f"Expected one project plan for {feature}.")
    text = plans[0].read_text(encoding="utf-8-sig")
    header = re.match(r"---\n(.*?)\n---(?:\n|$)", text, re.S)
    if header and re.search(r"^phase: +accepted *(?:#.*)?$", header[1], re.M):
        return None

    # Only the current checkpoint is authoritative. Preserve historical decisions.
    body = "\n".join(plan_lines(text))
    sections = re.split(r"^## Development state[ \t]*$", body, flags=re.M)
    if len(sections) > 2:
        raise ValueError("Duplicate development state.")
    if len(sections) == 1:
        return None
    state = re.split(r"^#{1,2} ", sections[1], maxsplit=1, flags=re.M)[0]
    fields = [line.strip() for line in state.splitlines()
              if re.match(r"^\s*[-*]?\s*collaboration override\b", line, re.I)]
    if not fields:
        return None
    field = re.fullmatch(r"- Collaboration override: ([a-z]+)", fields[0])
    if len(fields) != 1 or not field or field[1] not in (*DELEGATED, "inherit"):
        raise ValueError("Expected one collaboration override with a valid mode or inherit.")
    return None if field[1] == "inherit" else field[1]


def resolve(root, feature=None):
    root = root.resolve()
    project = project_mode(root)
    override = feature_mode(root, feature) if feature is not None else None
    mode = override or project or "strict"
    source = "feature" if override else "project" if project else "default"
    return {"mode": mode, "source": source, "delegated": list(DELEGATED[mode])}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--feature", help="Existing feature slug in this project")
    args = parser.parse_args()
    try:
        print(json.dumps(resolve(Path.cwd(), args.feature)))
    except (OSError, ValueError) as error:
        parser.error(str(error))
