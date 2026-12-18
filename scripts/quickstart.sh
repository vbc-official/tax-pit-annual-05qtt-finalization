#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="041"
SKILL_SLUG="tax-pit-annual-05qtt-finalization"
REPO_URL="https://github.com/vbc-official/tax-pit-annual-05qtt-finalization.git"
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
  printf '  - %s: %s\n' "Tổng hợp 12 bảng lương năm" "Chi tiết thu nhập thực trả cả năm (từ 01/01 đến 31/12 theo thời điểm thực chi), các khoản bảo hiểm và thuế đã khấu trừ."
  printf '  - %s: %s\n' "Giấy ủy quyền quyết toán" "Mẫu 08/UQ-QTT-TNCN có chữ ký của các nhân viên đủ điều kiện ủy quyền."
  printf '  - %s: %s\n' "Hồ sơ người phụ thuộc" "Danh sách đăng ký người phụ thuộc thành công trong năm, ngày bắt đầu và kết thúc tính giảm trừ."
  printf '  - %s: %s\n' "Tờ khai 05/KK-TNCN 12 tháng/4 quý" "Tổng số thuế TNCN đã kê khai và đã nộp vào NSNN trong năm để đối chiếu bù trừ."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Tờ khai 05/QTT-TNCN kèm đủ 3 bảng kê 05-1BK, 05-2BK, 05-3BK."
  printf '%s\n' "2. [ ] Bộ Giấy ủy quyền quyết toán Mẫu 08/UQ-QTT-TNCN của nhân viên đủ điều kiện."
  printf '%s\n' "3. [ ] Bảng đối chiếu 3 bên: Chi phí lương TK 334 - Tổng 05/KK-TNCN các kỳ - Quyết toán 05/QTT-TNCN."
  printf '%s\n' "4. [ ] Chứng từ khấu trừ thuế TNCN điện tử đã cấp cho nhóm nhân viên tự quyết toán."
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
