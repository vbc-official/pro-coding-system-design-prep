#!/usr/bin/env python3
"""Python runner and input validator for pro-coding-system-design-prep."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "478",
  "slug": "pro-coding-system-design-prep",
  "title": "Structured Coding and System Design Interview Preparation Plan",
  "description": "Builds a time-boxed, pattern-based coding and system design interview preparation plan calibrated to target company tiers, current skill gaps, and available weekly hours.",
  "category": "Career, Productivity & Creator",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Target Role & Level",
      "detail": "Target track (e.g., Backend, Full-Stack, ML Infra) and level (Junior, Mid, Senior, Staff)."
    },
    {
      "field": "Timeline & Weekly Hours",
      "detail": "Number of weeks until target interview loop and realistic weekly study hours."
    },
    {
      "field": "Current Baseline & Language",
      "detail": "Primary interview programming language and self-assessment on DSA and system design."
    },
    {
      "field": "Target Company Archetype",
      "detail": "Big Tech / FAANG-style, high-growth startup (practical/take-home), or domain-specific."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Diagnose Baseline and Allocate Study Ratios",
      "actions": [
        "Split weekly hours across Coding Patterns, System Design, Behavioral Prep, and Timed Mocks based on target level.",
        "Select a single primary interview language and set up a distraction-free plain-editor practice environment."
      ]
    },
    {
      "stepTitle": "Sequence the Core Coding Pattern Curriculum",
      "actions": [
        "Order topics from foundational to advanced: Arrays/Hashing, Two Pointers/Sliding Window, Stacks/Queues, Trees/Graphs (BFS/DFS), Binary Search, Heaps, Backtracking, and Dynamic Programming.",
        "Assign 3-5 representative medium problems per pattern with strict 35-minute attempt caps before reviewing solutions."
      ]
    },
    {
      "stepTitle": "Structure System Design Building Blocks",
      "actions": [
        "Cover core primitives: Load Balancing, Caching, Database Sharding/Replication, Message Queues, Rate Limiting, and Observability.",
        "Practice a 45-minute design framework: Requirements & Scale (5m), High-Level API/Data Model (10m), Deep Dives & Bottlenecks (25m), Wrap-up (5m)."
      ]
    },
    {
      "stepTitle": "Establish the Spaced Repetition & Error Log",
      "actions": [
        "Create a tracking sheet logging Problem, Pattern, First-Attempt Status, Root Cause of Mistake, and Next Review Date.",
        "Schedule 20% of weekly time exclusively for re-solving flagged problems from scratch."
      ]
    },
    {
      "stepTitle": "Schedule Mock Interviews and Final Taper",
      "actions": [
        "Book bi-weekly timed mocks (self-recorded or peer) starting in Week 3 to practice verbalizing thought processes.",
        "Plan a low-stress final 48-hour taper focused on light review, sleep hygiene, and environment setup."
      ]
    }
  ],
  "rules": [
    "35-Minute Struggle Cap: Spend max 25-35 minutes stuck on a coding problem; then study the optimal pattern, close it, and re-implement from memory 24 hours later.",
    "Level Allocation Heuristic: Junior/Mid = 70% Coding / 15% Design / 15% Behavioral; Senior+ = 40% Coding / 40% System Design / 20% Behavioral.",
    "Back-of-the-Envelope Anchor: Memorize powers of 2, 10^6 requests/day ~ 12 QPS, and rough SSD/RAM/network latencies."
  ],
  "pitfalls": [
    "Grinding 10 Easy problems a day for dopamine while avoiding Graphs or Dynamic Programming.",
    "Jumping straight into coding during practice without clarifying edge cases, constraints, and complexity targets.",
    "Memorizing system design architectures for 'Design Twitter' without understanding why a specific database or queue was chosen.",
    "Cramming late into the night before interviews, degrading working memory and composure."
  ],
  "checklist": [
    "Week-by-week study schedule tailored to available hours and interview date.",
    "Prioritized coding pattern checklist with representative problem types.",
    "System design 45-minute execution script and core trade-off cheat sheet.",
    "Spaced-repetition error log template ready for daily tracking."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
