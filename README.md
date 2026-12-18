# Structured Coding and System Design Interview Preparation Plan (Lộ trình ôn luyện phỏng vấn Coding và System Design có cấu trúc)

> **Category / Danh mục:** Career, Productivity & Creator | **Repository:** `vbc-official/pro-coding-system-design-prep` | **License:** MIT

- **EN:** Builds a time-boxed, pattern-based coding and system design interview preparation plan calibrated to target company tiers, current skill gaps, and available weekly hours.
- **VI:** **Lộ trình ôn luyện phỏng vấn Coding và System Design có cấu trúc** - Xây dựng kế hoạch luyện thi Coding và System Design theo dạng bài và giới hạn thời gian, căn chỉnh theo cấp độ công ty mục tiêu, lỗ hổng kỹ năng và quỹ giờ hàng tuần.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Structured Coding and System Design Interview Preparation Plan** (**Lộ trình ôn luyện phỏng vấn Coding và System Design có cấu trúc**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Preparing for software engineering interviews (mid-level to staff) within a 4-to-12-week timeline.
- Shifting from random problem grinding to deliberate pattern mastery and spaced repetition.
- Structuring system design study around core distributed systems primitives and trade-off articulation.
- Running realistic mock interview loops and post-mortem error logs.

**Sample Prompts (EN / VI):**
- *"Use `pro-coding-system-design-prep` to execute Structured Coding and System Design Interview Preparation Plan for my current project."*
- *"Áp dụng skill `pro-coding-system-design-prep` (Lộ trình ôn luyện phỏng vấn Coding và System Design có cấu trúc) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Structured Coding and System Design Interview Preparation Plan."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Patterns Over Problem Counts: Mastering 15-20 core algorithmic patterns beats memorizing 400 disconnected solutions.
- Spaced Repetition & Error Logging: Re-solve failed or slow problems at 3-day and 14-day intervals until recall is automatic.
- Trade-Offs Drive System Design: Seniority is judged by how clearly you justify choices under constraints, not by drawing buzzword boxes.
- Simulated Pressure: Practice thinking aloud, clarifying requirements, and coding without IDE autocomplete.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Role & Level** | Target track (e.g., Backend, Full-Stack, ML Infra) and level (Junior, Mid, Senior, Staff). |
| **Timeline & Weekly Hours** | Number of weeks until target interview loop and realistic weekly study hours. |
| **Current Baseline & Language** | Primary interview programming language and self-assessment on DSA and system design. |
| **Target Company Archetype** | Big Tech / FAANG-style, high-growth startup (practical/take-home), or domain-specific. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Target Role & Level": "<Target track (e.g., Backend, Full-Stack, ML Infr>",
  "Timeline & Weekly Hours": "<Number of weeks until target interview loop and >",
  "Current Baseline & Language": "<Primary interview programming language and self->",
  "Target Company Archetype": "<Big Tech / FAANG-style, high-growth startup (pra>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Diagnose Baseline and Allocate Study Ratios
  - Split weekly hours across Coding Patterns, System Design, Behavioral Prep, and Timed Mocks based on target level.
  - Select a single primary interview language and set up a distraction-free plain-editor practice environment.

### Step 2: Sequence the Core Coding Pattern Curriculum
  - Order topics from foundational to advanced: Arrays/Hashing, Two Pointers/Sliding Window, Stacks/Queues, Trees/Graphs (BFS/DFS), Binary Search, Heaps, Backtracking, and Dynamic Programming.
  - Assign 3-5 representative medium problems per pattern with strict 35-minute attempt caps before reviewing solutions.

### Step 3: Structure System Design Building Blocks
  - Cover core primitives: Load Balancing, Caching, Database Sharding/Replication, Message Queues, Rate Limiting, and Observability.
  - Practice a 45-minute design framework: Requirements & Scale (5m), High-Level API/Data Model (10m), Deep Dives & Bottlenecks (25m), Wrap-up (5m).

### Step 4: Establish the Spaced Repetition & Error Log
  - Create a tracking sheet logging Problem, Pattern, First-Attempt Status, Root Cause of Mistake, and Next Review Date.
  - Schedule 20% of weekly time exclusively for re-solving flagged problems from scratch.

### Step 5: Schedule Mock Interviews and Final Taper
  - Book bi-weekly timed mocks (self-recorded or peer) starting in Week 3 to practice verbalizing thought processes.
  - Plan a low-stress final 48-hour taper focused on light review, sleep hygiene, and environment setup.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- 35-Minute Struggle Cap: Spend max 25-35 minutes stuck on a coding problem; then study the optimal pattern, close it, and re-implement from memory 24 hours later.
- Level Allocation Heuristic: Junior/Mid = 70% Coding / 15% Design / 15% Behavioral; Senior+ = 40% Coding / 40% System Design / 20% Behavioral.
- Back-of-the-Envelope Anchor: Memorize powers of 2, 10^6 requests/day ~ 12 QPS, and rough SSD/RAM/network latencies.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Grinding 10 Easy problems a day for dopamine while avoiding Graphs or Dynamic Programming.
- [!] Jumping straight into coding during practice without clarifying edge cases, constraints, and complexity targets.
- [!] Memorizing system design architectures for 'Design Twitter' without understanding why a specific database or queue was chosen.
- [!] Cramming late into the night before interviews, degrading working memory and composure.

### Verification Checklist
- [ ] Week-by-week study schedule tailored to available hours and interview date.
- [ ] Prioritized coding pattern checklist with representative problem types.
- [ ] System design 45-minute execution script and core trade-off cheat sheet.
- [ ] Spaced-repetition error log template ready for daily tracking.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pro-coding-system-design-prep.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pro-coding-system-design-prep` (Windows) or `~/.gemini/config/plugins/pro-coding-system-design-prep` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pro-coding-system-design-prep/` into `.agents/skills/pro-coding-system-design-prep` or `.claude/skills/pro-coding-system-design-prep`.

### Repository Layout / Cấu trúc tệp
```text
pro-coding-system-design-prep/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pro-coding-system-design-prep/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
