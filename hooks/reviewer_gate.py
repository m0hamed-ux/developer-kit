"""PreToolUse check for Developer Kit final reviewers in Codex and Claude Code."""

import json
from pathlib import Path
import re
import sys
import tomllib


ROLES = {
    "requirements-reviewer": "requirements",
    "design-reviewer": "design",
    "refactoring-checker": "refactoring",
}
FLAGS = ("implementation_complete", "refactoring_complete", "required_checks_passed")
SWITCHES = ("reviewers", *ROLES.values())
HEADER = "Developer-Kit-Review:"


def reviewer_request(args):
    """Use an explicit first line because multiple features can be in progress."""
    parts = [args.get("message", ""), args.get("prompt", "")]
    parts.extend(item.get("text", "") for item in args.get("items") or [] if isinstance(item, dict))
    text = "\n".join(part for part in parts if isinstance(part, str)).strip()
    names = {args.get("task_name"), args.get("agent_type"), args.get("subagent_type")}
    hints = {
        role for role in ROLES
        if role in names or "dk_" + role.replace("-", "_") in names
        or f"$developer-kit:{role}" in text
        or f"/developer-kit:{role}" in text
        or f"/skills/{role}/SKILL.md" in text.replace("\\", "/")
    }
    if not hints and HEADER not in text:
        return None
    match = re.fullmatch(r"Developer-Kit-Review: ([a-z-]+) ([a-z0-9]+(?:-[a-z0-9]+)*)",
                         text.partition("\n")[0].strip())
    if not match or text.count(HEADER) != 1:
        raise ValueError("Expected first line 'Developer-Kit-Review: <role> <feature-slug>'.")
    role, slug = match.groups()
    if role not in ROLES or hints - {role}:
        raise ValueError("Unknown or conflicting Developer Kit reviewer identity.")
    return ROLES[role], slug


def project_root(cwd):
    here = Path(cwd).resolve(strict=True)
    for path in (here, *here.parents):
        if (path / ".git").exists() or (path / ".codex/developer-kit.toml").exists():
            return path
        if (path / "docs/features").is_dir():
            return path
    raise ValueError("Cannot locate the project from the hook working directory.")


def project_settings(root):
    path = root / ".codex/developer-kit.toml"
    if not path.exists():
        return {}
    if not path.resolve().is_relative_to(root):
        raise ValueError("Reviewer configuration must stay inside the project.")
    with path.open("rb") as stream:
        config = tomllib.load(stream)
    table = config.get("reviewers", {})
    if not isinstance(table, dict) or table.keys() - {"enabled", *ROLES.values()}:
        raise ValueError("Invalid [reviewers] configuration.")
    settings = {}
    for name in SWITCHES:
        entry = table if name == "reviewers" else table.get(name, {})
        if not isinstance(entry, dict) or (name != "reviewers" and entry.keys() - {"enabled"}):
            raise ValueError(f"Invalid reviewer table for {name}.")
        if "enabled" in entry:
            if not isinstance(entry["enabled"], bool):
                raise ValueError(f"{name}.enabled must be a boolean.")
            settings[name] = entry["enabled"]
    return settings


def feature_plan(root, slug):
    folder = root / "docs/features"
    paths = [folder / f"{slug}.md", folder / slug / "plan.md"]
    existing = [p for p in paths if p.is_file()]
    if len(existing) != 1 or not existing[0].resolve().is_relative_to(root):
        raise ValueError(f"Expected one plan for {slug} under docs/features/.")
    lines = existing[0].read_text(encoding="utf-8-sig").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("Missing feature review frontmatter.")
    end = lines.index("---", 1)
    # The plan format uses only flat YAML scalars. Reject ambiguous values.
    metadata = {}
    booleans = {*FLAGS, *(f"{name}_enabled" for name in SWITCHES)}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        field = re.fullmatch(r"([a-z_]+): +([a-z0-9-]+) *(?:#.*)?", line)
        if not field or field[1] in metadata:
            raise ValueError("Invalid or duplicate feature metadata field.")
        name, value = field.groups()
        if name in booleans:
            if value not in ("true", "false"):
                raise ValueError(f"{name} must be true or false.")
            value = value == "true"
        elif name not in ("feature", "phase", "review_status"):
            raise ValueError(f"Unsupported feature metadata field {name}.")
        metadata[name] = value
    if metadata.get("feature") != slug:
        raise ValueError("Feature name does not match the requested plan.")
    return metadata, lines[end + 1:]


def verify_checklist(lines):
    """Check all required AC and scenario boxes, ignoring examples and deferred work."""
    active = found = False
    fence = None
    criteria = set()
    current = None
    scenarios = 0
    for line in lines:
        stripped = line.strip()
        if fence:
            if stripped.startswith(fence) and not stripped[len(fence):].strip(fence[0]):
                fence = None
            continue
        if stripped.startswith(("```", "~~~")):
            fence = stripped[:3]
            continue
        if re.match(r"^#{1,2}\s", line):
            active = line.strip().lower() == "## acceptance criteria"
            if active and found:
                raise ValueError("Duplicate acceptance checklist.")
            found |= active
        if not active:
            continue
        box = re.match(r"^\s*[-*+] +\[([ xX])\] +(.+)", line)
        if not box:
            if re.match(r"^\s*[-*+] +(?:\[|\**AC\d+)", line):
                raise ValueError("Malformed checklist entry.")
            continue
        if box[1] == " ":
            raise ValueError(f"Unfinished checklist item: {box[2][:100]}")
        criterion = re.match(r"\**(AC[1-9]\d*)\b", box[2])
        if criterion:
            if current and not scenarios:
                raise ValueError(f"Missing verified scenario for {current}.")
            current = criterion[1]
            if current in criteria:
                raise ValueError(f"Duplicate criterion {current}.")
            criteria.add(current)
            scenarios = 0
        elif not current or not line[0].isspace():
            raise ValueError("Expected a numbered criterion with nested scenarios.")
        else:
            scenarios += 1
    if not current or not scenarios or fence:
        raise ValueError("Missing or incomplete acceptance checklist.")


def check(event):
    if event.get("tool_name") not in {"spawn_agent", "Agent"}:
        return
    request = reviewer_request(event["tool_input"])
    if not request:
        return
    role, slug = request
    root = project_root(event["cwd"])
    settings = project_settings(root)
    metadata, body = feature_plan(root, slug)
    for key in ("reviewers", role):
        if not metadata.get(f"{key}_enabled", settings.get(key, True)):
            raise ValueError(f"{key} disabled for {slug}. Keep this check with the main agent.")
    if metadata.get("phase") != "final-review" or metadata.get("review_status") != "pending":
        raise ValueError(f"{slug} is not pending final review.")
    for field in FLAGS:
        if metadata.get(field) is not True:
            raise ValueError(f"{slug} is missing {field}: true.")
    verify_checklist(body)


if __name__ == "__main__":
    try:
        check(json.load(sys.stdin.buffer))
    except (ValueError, OSError, TypeError, KeyError, AttributeError, RuntimeError) as error:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": f"Developer Kit: {error}",
        }}))
    else:
        # Leave unrelated calls and eligible reviews to normal host permissions.
        print("{}")
