#!/usr/bin/env python3
"""Python runner and input validator for aia-sop-to-agent-skill-compiler."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "466",
  "slug": "aia-sop-to-agent-skill-compiler",
  "title": "Chuyển đổi tài liệu SOP vận hành truyền thống thành AI Agent Skill chuẩn",
  "description": "Biên dịch các tài liệu quy trình vận hành chuẩn (SOP) dạng văn bản dài dòng dành cho con người thành AI Agent Skill có cấu trúc rõ ràng: điều kiện kích hoạt, đầu vào bắt buộc, các bước thực thi tuần tự, quy tắc kiểm soát và checklist nghiệm thu.",
  "category": "AI Agent, Tự động hóa & BI Dữ liệu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Tài liệu SOP gốc",
      "detail": "File DOCX, PDF, Notion hoặc bản ghi hướng dẫn công việc thực tế từ trưởng bộ phận."
    },
    {
      "field": "Phạm vi tự động hóa (Autonomy Level)",
      "detail": "AI chỉ tư vấn/soạn thảo (Copilot) hay được phép gọi tool/API thực thi trực tiếp (Autonomous Agent)."
    },
    {
      "field": "Công cụ & Quyền hạn sẵn có",
      "detail": "Danh sách API/MCP/Tool mà Agent được phép dùng khi chạy Skill này."
    },
    {
      "field": "Các trường hợp ngoại lệ thực tế",
      "detail": "Những tình huống hay gặp ngoài quy trình chuẩn và cách chuyên gia thường xử lý."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm toán SOP gốc và bóc tách lỗ hổng mơ hồ",
      "actions": [
        "Đọc toàn bộ SOP gốc và đánh dấu mọi cụm từ mơ hồ không có ngưỡng đo (ví dụ: 'nếu đơn lớn', 'kiểm tra kỹ', 'báo sếp khi cần').",
        "Phỏng vấn nhanh hoặc liệt kê câu hỏi làm rõ để chuyển đổi thành quy tắc định lượng (ví dụ: 'đơn lớn' -> 'giá trị >= 50 triệu VND')."
      ]
    },
    {
      "stepTitle": "Xác định ranh giới Trigger, Inputs và Guardrails",
      "actions": [
        "Viết phần Trigger (`whenToUse`) rõ ràng gồm các tình huống nên kích hoạt và tình huống KHÔNG nên kích hoạt để tránh Agent gọi nhầm skill.",
        "Liệt kê đầy đủ `inputsRequired` kèm hành động bắt buộc: nếu thiếu đầu vào quan trọng thì Agent phải hỏi lại người dùng chứ không tự bịa."
      ]
    },
    {
      "stepTitle": "Biên dịch các bước thực hiện thành chuỗi hành động xác định",
      "actions": [
        "Chuyển văn xuôi thành các bước tuần tự (Step 1..N), mỗi bước nêu rõ động từ hành động, công cụ sử dụng và điều kiện rẽ nhánh If/Else.",
        "Đánh dấu rõ các điểm kiểm duyệt của con người (Human Approval Gate) trước các hành động không thể hoàn tác (gửi email hàng loạt, xóa dữ liệu, chuyển tiền)."
      ]
    },
    {
      "stepTitle": "Đóng gói Công thức, Lỗi thường gặp và Checklist nghiệm thu",
      "actions": [
        "Tách riêng các công thức tính toán, ngưỡng phê duyệt và quy định pháp lý/nội bộ thành mục Rules bất biến.",
        "Chuyển hóa kinh nghiệm xương máu của nhân sự cũ thành mục Common Pitfalls và tạo Checklist đầu ra để Agent tự kiểm tra trước khi trả kết quả."
      ]
    },
    {
      "stepTitle": "Chạy thử nghiệm (Dry-run) với 3 kịch bản thực tế",
      "actions": [
        "Nạp file Skill vừa biên dịch vào Agent và chạy thử 3 tình huống: 1 ca chuẩn, 1 ca thiếu dữ liệu đầu vào, 1 ca ngoại lệ rủi ro cao.",
        "Tinh chỉnh lại câu chữ ở những bước Agent hiểu sai hoặc bỏ sót cho đến khi kết quả ổn định."
      ]
    }
  ],
  "rules": [
    "Quy tắc không mơ hồ (Zero-Ambiguity Rule): Mọi điều kiện rẽ nhánh trong Agent Skill phải có ngưỡng số học, danh sách giá trị cụ thể hoặc câu hỏi xác nhận.",
    "Nguyên tắc Fail-Safe: Mọi bước có tác động bên ngoài (External Side Effect) phải đứng sau bước kiểm tra điều kiện và/hoặc xác nhận của con người.",
    "Kích thước chuẩn: Giữ mỗi Skill tập trung vào 1 quy trình đơn nhất (Single Responsibility), không nhồi nhét nhiều phòng ban vào 1 file."
  ],
  "pitfalls": [
    "Copy nguyên văn tài liệu SOP dài 20 trang vào System Prompt khiến AI bị quá tải ngữ cảnh và quên mất các bước ở giữa.",
    "Quên quy định hành vi khi thiếu thông tin đầu vào khiến AI tự chế số liệu để điền cho đủ mẫu.",
    "Không tách riêng điều kiện không kích hoạt dẫn đến Agent áp dụng nhầm quy trình."
  ],
  "checklist": [
    "Bảng kiểm toán lỗ hổng SOP gốc (danh sách các điểm mơ hồ đã được định lượng hóa).",
    "File AI Agent Skill hoàn chỉnh (YAML frontmatter + các mục chuẩn hóa).",
    "Sơ đồ các điểm Human Approval Gate và danh sách Tool được phép gọi.",
    "Kết quả chạy thử 3 kịch bản (Chuẩn - Thiếu input - Ngoại lệ)."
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
