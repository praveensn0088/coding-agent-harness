
from pathlib import Path

SKILLS_ROOT = Path(__file__).resolve().parent / "definitions"


def load_skill(skill_name: str) -> str:
    """Load a skill definition by name."""

    if not skill_name.strip():
        raise ValueError("Skill name cannot be empty.")

    skill_path = (SKILLS_ROOT / skill_name / "SKILL.md").resolve()

    if not skill_path.is_relative_to(SKILLS_ROOT.resolve()):
        raise ValueError("Invalid skill path.")

    if not skill_path.exists():
        raise FileNotFoundError(f"Skill not found: {skill_name}")

    if not skill_path.is_file():
        raise ValueError(f"Invalid skill definition: {skill_name}")

    return skill_path.read_text(encoding="utf-8")
