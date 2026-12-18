import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
