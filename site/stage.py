"""Prepares everything the website needs, from the vault.

  python site/stage.py <content_dir> <ai_dir> <site_url>

  <content_dir>  a copy of the notes for Quartz, with Home.md as the front page (index.md)
  <ai_dir>       the AI files: bible.md, recipes/<recipe>.md, layouts/, utilities/<tool>/, and llms.txt (an index of them)
  <site_url>     e.g. https://oolongstudios.github.io/oolong-ai-level-design-bible

Runs tools/build.py first, so a broken note stops the publish.
"""
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
SKIP = {".git", ".github", ".obsidian", "_Templates", "tools", "site", "ai", "README.md"}   # ai/ = committed bible.md, README.md = the GitHub front page


def slug(name):
    plain = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()   # Pokémon -> Pokemon
    return re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")


def main():
    content, ai, site_url = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3].rstrip("/")

    # 1) Check notes and build the AI files (fails the publish on any note error).
    subprocess.run([sys.executable, str(VAULT / "tools" / "build.py")], check=True)
    built = VAULT.parent / (VAULT.name + "_build")

    # 2) Notes for Quartz.
    if content.exists():
        shutil.rmtree(content)
    content.mkdir(parents=True)
    for item in VAULT.iterdir():
        if item.name in SKIP or item.name.startswith("."):
            continue
        if item.name == "Game Layout Data":
            # Only the notes go on the website; the raw level files are served under ai/layouts/.
            (content / item.name).mkdir()
            for note in item.glob("*.md"):
                shutil.copy2(note, content / item.name / note.name)
            for pic in list(item.glob("*/*.svg")) + list(item.glob("*/*.png")):  # pictures the notes embed
                (content / item.name / pic.parent.name).mkdir(exist_ok=True)
                shutil.copy2(pic, content / item.name / pic.parent.name / pic.name)
        elif item.name == "Utilities":
            # Only the notes go on the website; each tool's files are served under ai/utilities/.
            (content / item.name).mkdir()
            for note in item.glob("*.md"):
                shutil.copy2(note, content / item.name / note.name)
        elif item.is_dir():
            shutil.copytree(item, content / item.name)
        elif item.suffix == ".md":
            shutil.copy2(item, content / item.name)
    # Quartz makes a redirect page per alias; drop aliases that can't be file names (like "Weighted A*").
    # Only in this website copy: Obsidian and bible.md keep them.
    for note in content.rglob("*.md"):
        text = note.read_text(encoding="utf8")
        fixed = re.sub(r"(?m)^aliases: \[(.*)\]$",
                       lambda m: "aliases: [" + ", ".join(a for a in (x.strip() for x in m.group(1).split(","))
                                                         if a and not re.search(r'[*?:"<>|/\\]', a)) + "]", text)
        if fixed != text:
            note.write_text(fixed, encoding="utf8")
    # Quartz doesn't show properties, so show each note's combos as links at the end of the page.
    for note in content.rglob("*.md"):
        text = note.read_text(encoding="utf8")
        m = re.search(r"(?m)^combos: \[(.*)\]$", text)
        links = re.findall(r'"\[\[([^\]]+)\]\]"', m.group(1)) if m else []
        if links:
            note.write_text(text.rstrip("\n") + "\n\n**Combos:** " + " · ".join(f"[[{l}]]" for l in links) + "\n", encoding="utf8")
    # Layout notes list their maps by name only (keeps bible.md small); on the website make each name a link.
    for note in (content / "Game Layout Data").glob("*.md"):
        text = note.read_text(encoding="utf8")
        base = re.search(r"each is at `(\S+)/<Name>\.txt`", text)
        if not base:
            continue
        def linked(m, base=base.group(1)):
            names = [n.strip() for n in m.group(3).split(",")]
            return f"- **{m.group(1)}** ({m.group(2)}): " + " · ".join(f"[{n}]({base}/{n}.txt)" for n in names)
        note.write_text(re.sub(r"(?m)^- \*\*(.+?)\*\* \((\d+)\): (.+)$", linked, text), encoding="utf8")
    home = (content / "Home.md").read_text(encoding="utf8")
    (content / "index.md").write_text("---\ntitle: Oolong AI Level Design Bible\n---\n" + home.split("\n", 1)[1], encoding="utf8")
    (content / "Home.md").unlink()

    # 3) AI files, with URL-friendly names.
    if ai.exists():
        shutil.rmtree(ai)
    (ai / "recipes").mkdir(parents=True)
    shutil.copy2(built / "bible.md", ai / "bible.md")
    recipes = []
    for f in sorted((built / "Recipes").glob("*.md")):
        shutil.copy2(f, ai / "recipes" / f"{slug(f.stem)}.md")
        recipes.append((f.stem, f"{site_url}/ai/recipes/{slug(f.stem)}.md"))

    layout_dir = VAULT / "Game Layout Data"
    layouts = []
    (ai / "layouts").mkdir()
    shutil.copy2(layout_dir / "VGLC-LICENSE.txt", ai / "layouts" / "VGLC-LICENSE.txt")
    for note in sorted(layout_dir.glob("*.md")):
        dest = ai / "layouts" / slug(note.stem)
        shutil.copytree(layout_dir / note.stem, dest)
        body = note.read_text(encoding="utf8").split("---", 2)[2].strip()
        (dest / "README.md").write_text(f"# {note.stem}\n\n{body}\n", encoding="utf8")
        layouts.append((note.stem, f"{site_url}/ai/layouts/{slug(note.stem)}/README.md"))

    tools = []
    for note in sorted((VAULT / "Utilities").glob("*.md")):
        dest = ai / "utilities" / slug(note.stem)
        shutil.copytree(VAULT / "Utilities" / note.stem, dest, ignore=shutil.ignore_patterns("__pycache__"))
        body = note.read_text(encoding="utf8").split("---", 2)[2].strip()
        (dest / "README.md").write_text(f"# {note.stem}\n\n{body}\n", encoding="utf8")
        tools.append((note.stem, f"{site_url}/ai/utilities/{slug(note.stem)}/README.md"))

    lines = [
        "# Oolong AI Level Design Bible",
        "",
        "> Named level design terms (algorithms, techniques, game examples, references, recipes) with the exact settings to use.",
        "",
        "Use the terms exactly as defined, including their Settings. If you use a technique that isn't defined, say so.",
        "",
        "Source (the notes, on GitHub): https://github.com/OolongStudios/oolong-ai-level-design-bible",
        "",
        "## Everything",
        "",
        f"- [bible.md]({site_url}/ai/bible.md): every note in one file",
        "",
        "## Recipes (each includes every note it uses)",
        "",
    ] + [f"- [{name}]({url})" for name, url in recipes] + [
        "",
        "## Game layout data (real levels as raw text; each README has the legend and links to every level file)",
        "",
    ] + [f"- [{name}]({url})" for name, url in layouts] + [
        "",
        "## Utilities (small ready-made tools; each README says how to run it and links its files)",
        "",
    ] + [f"- [{name}]({url})" for name, url in tools]
    (ai / "llms.txt").write_text("\n".join(lines) + "\n", encoding="utf8")
    print(f"Staged notes in {content} and {len(recipes)} recipes, {len(layouts)} layout sets, {len(tools)} utilities, bible.md + llms.txt in {ai}")


if __name__ == "__main__":
    main()
