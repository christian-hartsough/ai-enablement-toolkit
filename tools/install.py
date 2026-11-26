"""Install the toolkit's agent and skills where Claude Code, Codex, or claude.ai can use them.

    python tools/install.py claude <project-folder>   # add to one project
    python tools/install.py codex <project-folder>
    python tools/install.py claude --personal         # every project on this machine
    python tools/install.py codex --personal
    python tools/install.py claude-ai <output-folder> # skill ZIPs + Project instructions

It copies from the generated Claude/ and Codex/ folders, so run
`python tools/sync.py` first if you've edited source/. Re-run it after a
`git pull` to update. Only the toolkit's own skill folders and agent file are
replaced; other skills and settings in the destination are left alone.
"""

import argparse
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# For each tool: where its generated files live in this repo, and the folder
# layout it expects inside a project or the home folder.
TOOLS = {
    "claude": {
        "repo": ROOT / "Claude",
        "skills": ".claude/skills",
        "agents": ".claude/agents",
    },
    "codex": {
        "repo": ROOT / "Codex",
        "skills": ".agents/skills",
        "agents": ".codex/agents",
    },
}


def install(tool, destination):
    """Copy the agent and skills for `tool` into `destination`."""
    layout = TOOLS[tool]
    written = []

    # Replace each toolkit skill folder wholesale so removed files don't linger.
    for skill in sorted((layout["repo"] / layout["skills"]).iterdir()):
        if not skill.is_dir():
            continue
        target = destination / layout["skills"] / skill.name
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(skill, target, ignore=shutil.ignore_patterns("__pycache__"))
        written.append(target)

    # Agent files are single files; overwrite only the toolkit's own.
    agents = destination / layout["agents"]
    agents.mkdir(parents=True, exist_ok=True)
    for agent in sorted((layout["repo"] / layout["agents"]).iterdir()):
        shutil.copy2(agent, agents / agent.name)
        written.append(agents / agent.name)
    return written


def build_claude_ai(output):
    """Write one ZIP per skill, plus the agent's instructions for a Project.

    claude.ai expects each ZIP to contain the skill folder at its root.
    claude.ai has no custom agents, so the agent's instructions are written
    to a text file to paste into a Project's instructions instead.
    """
    output.mkdir(parents=True, exist_ok=True)
    layout = TOOLS["claude"]
    written = []
    for skill in sorted((layout["repo"] / layout["skills"]).iterdir()):
        if not skill.is_dir():
            continue
        archive = output / f"{skill.name}.zip"
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as bundle:
            for file in sorted(skill.rglob("*")):
                if file.is_file() and "__pycache__" not in file.parts:
                    bundle.write(file, Path(skill.name) / file.relative_to(skill))
        written.append(archive)

    # Strip the Claude Code front matter and its "preloaded skills" line,
    # which don't apply in claude.ai; keep the step-by-step instructions.
    agent = (layout["repo"] / layout["agents"] / "solution-thinking-partner.md")
    body = agent.read_text(encoding="utf-8").split("---", 2)[2].strip()
    paragraphs = [p for p in body.split("\n\n") if "preloaded skills" not in p]
    instructions = output / "Project instructions.md"
    instructions.write_text("\n\n".join(paragraphs) + "\n", encoding="utf-8")
    written.append(instructions)
    return written


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("target", choices=["claude", "codex", "claude-ai"])
    parser.add_argument("folder", nargs="?", type=Path,
                        help="Project folder, or output folder for claude-ai")
    parser.add_argument("--personal", action="store_true",
                        help="Install into your home folder for every project")
    args = parser.parse_args()

    if args.target == "claude-ai":
        if args.personal or args.folder is None:
            parser.error("claude-ai needs an output folder and no --personal.")
        written = build_claude_ai(args.folder.expanduser())
    else:
        if args.personal == (args.folder is not None):
            parser.error("Give either a project folder or --personal.")
        destination = Path.home() if args.personal else args.folder.expanduser()
        if not destination.is_dir():
            parser.error(f"Folder not found: {destination}")
        written = install(args.target, destination.resolve())

    for path in written:
        print(f"installed {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
