import asyncio
import json
from pathlib import Path

from app.services.parsers import parse_cv_json, parse_jobs_json
from app.services.skill_gap import analyze_skill_gap


async def main() -> None:
    jobs = parse_jobs_json(Path("examples/jobs.json").read_text(encoding="utf-8"))
    cv = parse_cv_json(Path("examples/cv.json").read_text(encoding="utf-8"))
    result = await analyze_skill_gap(jobs, cv)
    Path("examples/skill_gap_output.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print("Saved to examples/skill_gap_output.json")


if __name__ == "__main__":
    asyncio.run(main())
