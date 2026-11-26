"""Generate a standalone simulator with a custom roster from the Sites snapshot."""

import argparse
import html
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"Sites snapshot no longer has the expected marker: {old}")
    return source.replace(old, new, 1)


def build(config):
    if not isinstance(config, dict) or set(config) != {"title", "members", "initial_team_size"}:
        raise ValueError("Use title, members and initial_team_size in the factory JSON.")
    title, members, initial = (config[key] for key in ("title", "members", "initial_team_size"))
    if not isinstance(title, str) or not title.strip() or len(title) > 80:
        raise ValueError("Title must contain 1–80 characters.")
    if not isinstance(members, list) or not 3 <= len(members) <= 30:
        raise ValueError("List 3–30 member roles.")
    if any(not isinstance(role, str) or not role.strip() or len(role) > 40 for role in members):
        raise ValueError("Each member role must contain 1–40 characters.")
    if type(initial) is not int or not 3 <= initial <= len(members):
        raise ValueError("Initial team size must be between 3 and the number of roles.")

    source = (ROOT / "site/index.html").read_text(encoding="utf-8")
    source = replace_once(source, "<title>Tiny Software Factory</title>", f"<title>{html.escape(title)}</title>")
    source = replace_once(source, "<h1>Tiny software factory</h1>", f"<h1>{html.escape(title)}</h1>")
    source = replace_once(source, 'id="n" min="3" max="5" value="3"', f'id="n" min="3" max="{len(members)}" value="{initial}"')
    source = replace_once(source, 'id="no" for="n">3<', f'id="no" for="n">{initial}<')
    roles = json.dumps(members, ensure_ascii=True).replace("<", r"\u003c")
    setup = f"""const memberRoles = {roles};
const defaultSeats = A.splice(1);
for (const [index, role] of memberRoles.entries()) {{
  const seat = defaultSeats[index % defaultSeats.length];
  A.push({{...seat, n: role}});
}}
"""
    source = replace_once(source, "const $=id", setup + "const $=id")
    source = replace_once(source, "let st='idle',runs=[1,1,1,1,1,1]", "let st='idle',runs=A.map(()=>1)")
    source = replace_once(source, "runs=[1,1,1,1,1,1];log", "runs=A.map(()=>1);log")
    return source.replace("j<=5", "j<A.length")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.resolve() == (ROOT / "site/index.html").resolve():
        parser.error("Choose an output path outside site/index.html.")
    try:
        source = build(json.loads(args.config.read_text(encoding="utf-8")))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as output:
            output.write(source)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(args.output)


if __name__ == "__main__":
    sys.exit(main())
