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
