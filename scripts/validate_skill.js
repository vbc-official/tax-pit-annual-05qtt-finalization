#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
