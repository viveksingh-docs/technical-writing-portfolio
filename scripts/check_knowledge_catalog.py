"""Validate a fictional documentation catalog and its public source topics."""
import json
from pathlib import Path
import re
from urllib.parse import urlsplit, unquote
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def check_catalog(catalog, schema, read_text, exists):
    """Return errors; inject file operations to allow deterministic unit tests."""
    errors = []
    schema_errors = sorted(Draft202012Validator(schema).iter_errors(catalog),
                           key=lambda e: str(list(e.absolute_path)))
    if schema_errors:
        return ["Schema error at " + str(list(e.absolute_path)) + ": " + e.message
                for e in schema_errors]
    ids, paths = set(), set()
    for topic in catalog["topics"]:
        key, path = topic["id"], topic["path"]
        if key in ids:
            errors.append("Duplicate ID: " + key)
        if path in paths:
            errors.append("Duplicate path: " + path)
        ids.add(key)
        paths.add(path)
        if topic["access"] != "public" or topic["lifecycle"] != "current":
            errors.append("Publication guard: " + key + " is not current/public")
        if not exists(path):
            errors.append("Missing source path: " + path)
            continue
        body = read_text(path)
        if not re.match(r"^---\s*\n(?:.*\n)*?---\s*\n", body):
            errors.append("Missing Markdown front matter: " + path)
        if not re.search(r"^#\s+\S+", body, re.MULTILINE):
            errors.append("Missing H1: " + path)
        # These samples use inline Markdown links. Reference and HTML links
        # require a more comprehensive parser in a production documentation build.
        without_fences = re.sub(r"(?ms)^\x60{3}[^\n]*\n.*?^\x60{3}\s*$", "", body)
        for target in re.findall(r"\]\(([^)]+)\)", without_fences):
            destination = urlsplit(target)
            if destination.scheme or destination.netloc or not destination.path:
                continue
            if not exists(unquote(destination.path)):
                errors.append(f"Broken local link: {path} -> {target}")
    return errors


def main():
    catalog = json.loads((ROOT / "examples/knowledge-catalog.json").read_text(encoding="utf-8"))
    schema = json.loads((ROOT / "examples/knowledge-catalog.schema.json").read_text(encoding="utf-8"))

    def safe_path(name):
        result = (ROOT / name).resolve()
        return result if result.is_relative_to(ROOT) else None

    def exists(name):
        result = safe_path(name)
        return result is not None and result.is_file()

    def read_text(name):
        return safe_path(name).read_text(encoding="utf-8")

    errors = check_catalog(catalog, schema, read_text, exists)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"Passed: {len(catalog['topics'])} topic records; schema, uniqueness, access, lifecycle and local links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
