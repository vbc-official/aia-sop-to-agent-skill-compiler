#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="466"
SKILL_SLUG="aia-sop-to-agent-skill-compiler"
REPO_URL="https://github.com/vbc-official/aia-sop-to-agent-skill-compiler.git"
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
  printf '  - %s: %s\n' "Tài liệu SOP gốc" "File DOCX, PDF, Notion hoặc bản ghi hướng dẫn công việc thực tế từ trưởng bộ phận."
  printf '  - %s: %s\n' "Phạm vi tự động hóa (Autonomy Level)" "AI chỉ tư vấn/soạn thảo (Copilot) hay được phép gọi tool/API thực thi trực tiếp (Autonomous Agent)."
  printf '  - %s: %s\n' "Công cụ & Quyền hạn sẵn có" "Danh sách API/MCP/Tool mà Agent được phép dùng khi chạy Skill này."
  printf '  - %s: %s\n' "Các trường hợp ngoại lệ thực tế" "Những tình huống hay gặp ngoài quy trình chuẩn và cách chuyên gia thường xử lý."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng kiểm toán lỗ hổng SOP gốc (danh sách các điểm mơ hồ đã được định lượng hóa)."
  printf '%s\n' "2. [ ] File AI Agent Skill hoàn chỉnh (YAML frontmatter + các mục chuẩn hóa)."
  printf '%s\n' "3. [ ] Sơ đồ các điểm Human Approval Gate và danh sách Tool được phép gọi."
  printf '%s\n' "4. [ ] Kết quả chạy thử 3 kịch bản (Chuẩn - Thiếu input - Ngoại lệ)."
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
