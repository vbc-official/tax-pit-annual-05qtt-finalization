#!/usr/bin/env python3
"""Python runner and input validator for tax-pit-annual-05qtt-finalization."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "041",
  "slug": "tax-pit-annual-05qtt-finalization",
  "title": "Lập Quyết toán Thuế TNCN năm 05/QTT-TNCN và ủy quyền quyết toán",
  "description": "Hướng dẫn lập Quyết toán Thuế TNCN năm Mẫu 05/QTT-TNCN và các phụ lục 05-1BK, 05-2BK, 05-3BK; kiểm soát điều kiện ủy quyền quyết toán thay và xử lý số thuế nộp thừa hoặc còn phải nộp.",
  "category": "Thuế & Kế toán Doanh nghiệp 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Tổng hợp 12 bảng lương năm",
      "detail": "Chi tiết thu nhập thực trả cả năm (từ 01/01 đến 31/12 theo thời điểm thực chi), các khoản bảo hiểm và thuế đã khấu trừ."
    },
    {
      "field": "Giấy ủy quyền quyết toán",
      "detail": "Mẫu 08/UQ-QTT-TNCN có chữ ký của các nhân viên đủ điều kiện ủy quyền."
    },
    {
      "field": "Hồ sơ người phụ thuộc",
      "detail": "Danh sách đăng ký người phụ thuộc thành công trong năm, ngày bắt đầu và kết thúc tính giảm trừ."
    },
    {
      "field": "Tờ khai 05/KK-TNCN 12 tháng/4 quý",
      "detail": "Tổng số thuế TNCN đã kê khai và đã nộp vào NSNN trong năm để đối chiếu bù trừ."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Sàng lọc điều kiện ủy quyền quyết toán thuế TNCN",
      "actions": [
        "Đủ điều kiện ủy quyền: Chỉ có thu nhập từ tiền lương tại một nơi (HĐLĐ >= 3 tháng) và đang làm việc tại thời điểm quyết toán (hoặc có thu nhập vãng lai nơi khác <= 10 triệu/tháng đã khấu trừ 10% và không yêu cầu quyết toán phần này).",
        "Không đủ điều kiện ủy quyền (phải tự quyết toán và cấp chứng từ khấu trừ): Làm việc từ 2 nơi trở lên có HĐLĐ >= 3 tháng, đã nghỉ việc trước thời điểm quyết toán, hoặc có thu nhập vãng lai chưa khấu trừ đủ."
      ]
    },
    {
      "stepTitle": "Lập Bảng kê 05-1BK/QTT-TNCN (HĐLĐ >= 3 tháng)",
      "actions": [
        "Nhập toàn bộ cá nhân có HĐLĐ >= 3 tháng trong năm (kể cả người đã nghỉ việc, không phân biệt có phát sinh khấu trừ hay không).",
        "Tích chọn ô 'Cá nhân ủy quyền quyết toán thay' cho nhóm đủ điều kiện; tính lại giảm trừ gia cảnh đủ 12 tháng cho cá nhân ủy quyền (kể cả tháng không có thu nhập nếu làm đủ năm)."
      ]
    },
    {
      "stepTitle": "Lập Bảng kê 05-2BK/QTT-TNCN và 05-3BK/QTT-TNCN",
      "actions": [
        "Đưa toàn bộ lao động thời vụ (< 3 tháng), cộng tác viên, cá nhân không cư trú vào Bảng kê 05-2BK/QTT-TNCN.",
        "Khai báo đầy đủ thông tin người phụ thuộc (họ tên, ngày sinh, MST/CCCD, quan hệ, số tháng giảm trừ) vào Bảng kê 05-3BK/QTT-TNCN."
      ]
    },
    {
      "stepTitle": "Đối chiếu tổng hợp 05/QTT-TNCN với 05/KK-TNCN và Sổ kế toán",
      "actions": [
        "Khớp tổng số thuế đã khấu trừ trong năm trên 05-1BK + 05-2BK với tổng số thuế đã kê khai trên 12 tháng/4 quý 05/KK-TNCN.",
        "Xác định số thuế còn phải nộp thêm (thu của nhân viên nộp NSNN) hoặc số thuế nộp thừa (bù trừ kỳ sau hoặc hoàn trả cho nhân viên)."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ và cấp chứng từ khấu trừ cho người không ủy quyền",
      "actions": [
        "Nộp Tờ khai 05/QTT-TNCN và các bảng kê qua eTax trước hạn cuối tháng 3.",
        "Xuất Chứng từ khấu trừ thuế TNCN điện tử và Thư xác nhận thu nhập năm cho nhân viên không ủy quyền để họ tự quyết toán trước cuối tháng 4."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc tính thu nhập quyết toán TNCN: Tính theo thời điểm thực chi trả (Cash basis) từ 01/01 đến 31/12 (lương tháng 12 chi trả vào tháng 1 năm sau tính vào thu nhập năm sau).",
    "Cá nhân ủy quyền quyết toán thay: Giảm trừ bản thân được tính đủ 12 tháng (15,5 triệu x 12 = 186 triệu đồng/năm), người phụ thuộc tính đủ theo tháng phát sinh nghĩa vụ nuôi dưỡng.",
    "Tổng thuế TNCN còn phải nộp khi quyết toán = Tổng thuế phải nộp của người ủy quyền - Tổng thuế đã khấu trừ của người ủy quyền."
  ],
  "pitfalls": [
    "Đưa nhầm thu nhập của lương tháng 12 nhưng thực chi vào tháng 1 năm sau vào quyết toán năm hiện tại (nhầm với nguyên tắc dồn tích của TNDN).",
    "Không kê khai những nhân viên có thu nhập dưới ngưỡng chịu thuế (0 đồng thuế) vào Bảng kê 05-1BK.",
    "Cho nhân viên làm việc 2 nơi (hoặc mới chuyển công ty trong năm mà có thu nhập nơi cũ) ký giấy ủy quyền quyết toán thay."
  ],
  "checklist": [
    "Tờ khai 05/QTT-TNCN kèm đủ 3 bảng kê 05-1BK, 05-2BK, 05-3BK.",
    "Bộ Giấy ủy quyền quyết toán Mẫu 08/UQ-QTT-TNCN của nhân viên đủ điều kiện.",
    "Bảng đối chiếu 3 bên: Chi phí lương TK 334 - Tổng 05/KK-TNCN các kỳ - Quyết toán 05/QTT-TNCN.",
    "Chứng từ khấu trừ thuế TNCN điện tử đã cấp cho nhóm nhân viên tự quyết toán."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
