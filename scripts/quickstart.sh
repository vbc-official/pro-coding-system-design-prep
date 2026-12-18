#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="478"
SKILL_SLUG="pro-coding-system-design-prep"
REPO_URL="https://github.com/vbc-official/pro-coding-system-design-prep.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Target Role & Level" "Target track (e.g., Backend, Full-Stack, ML Infra) and level (Junior, Mid, Senior, Staff)."
  printf '  - %s: %s\n' "Timeline & Weekly Hours" "Number of weeks until target interview loop and realistic weekly study hours."
  printf '  - %s: %s\n' "Current Baseline & Language" "Primary interview programming language and self-assessment on DSA and system design."
  printf '  - %s: %s\n' "Target Company Archetype" "Big Tech / FAANG-style, high-growth startup (practical/take-home), or domain-specific."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Week-by-week study schedule tailored to available hours and interview date."
  printf '%s\n' "2. [ ] Prioritized coding pattern checklist with representative problem types."
  printf '%s\n' "3. [ ] System design 45-minute execution script and core trade-off cheat sheet."
  printf '%s\n' "4. [ ] Spaced-repetition error log template ready for daily tracking."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
