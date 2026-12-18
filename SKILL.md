---
name: pro-coding-system-design-prep
description: >-
  Use when: Preparing for software engineering interviews (mid-level to staff) within a 4-to-12-week timeline. Builds a time-boxed, pattern-based coding and system design interview preparation plan calibrated to target company tiers, current skill gaps, and available weekly hours. Produces: Week-by-week study schedule tailored to available hours and interview date. | Kích hoạt khi cần: Lộ trình ôn luyện phỏng vấn Coding và System Design có cấu trúc - Xây dựng kế hoạch luyện thi Coding và System Design theo dạng bài và giới hạn thời gian, căn chỉnh theo cấp độ công ty mục tiêu, lỗ hổng kỹ năng và quỹ giờ hàng tuần..
---

# Structured Coding and System Design Interview Preparation Plan (Lộ trình ôn luyện phỏng vấn Coding và System Design có cấu trúc)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Career, Productivity & Creator | **Repository:** `vbc-official/pro-coding-system-design-prep`
> **VI Summary:** Xây dựng kế hoạch luyện thi Coding và System Design theo dạng bài và giới hạn thời gian, căn chỉnh theo cấp độ công ty mục tiêu, lỗ hổng kỹ năng và quỹ giờ hàng tuần.

## 1. When to Use / Khi nào kích hoạt
- Preparing for software engineering interviews (mid-level to staff) within a 4-to-12-week timeline.
- Shifting from random problem grinding to deliberate pattern mastery and spaced repetition.
- Structuring system design study around core distributed systems primitives and trade-off articulation.
- Running realistic mock interview loops and post-mortem error logs.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Patterns Over Problem Counts: Mastering 15-20 core algorithmic patterns beats memorizing 400 disconnected solutions.
- Spaced Repetition & Error Logging: Re-solve failed or slow problems at 3-day and 14-day intervals until recall is automatic.
- Trade-Offs Drive System Design: Seniority is judged by how clearly you justify choices under constraints, not by drawing buzzword boxes.
- Simulated Pressure: Practice thinking aloud, clarifying requirements, and coding without IDE autocomplete.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Role & Level** | Target track (e.g., Backend, Full-Stack, ML Infra) and level (Junior, Mid, Senior, Staff). |
| **Timeline & Weekly Hours** | Number of weeks until target interview loop and realistic weekly study hours. |
| **Current Baseline & Language** | Primary interview programming language and self-assessment on DSA and system design. |
| **Target Company Archetype** | Big Tech / FAANG-style, high-growth startup (practical/take-home), or domain-specific. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- 35-Minute Struggle Cap: Spend max 25-35 minutes stuck on a coding problem; then study the optimal pattern, close it, and re-implement from memory 24 hours later.
- Level Allocation Heuristic: Junior/Mid = 70% Coding / 15% Design / 15% Behavioral; Senior+ = 40% Coding / 40% System Design / 20% Behavioral.
- Back-of-the-Envelope Anchor: Memorize powers of 2, 10^6 requests/day ~ 12 QPS, and rough SSD/RAM/network latencies.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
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
