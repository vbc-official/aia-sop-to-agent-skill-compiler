<#
.SYNOPSIS
PowerShell runner for standalone skill repository aia-sop-to-agent-skill-compiler.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/aia-sop-to-agent-skill-compiler'
)

$ErrorActionPreference = 'Stop'
$SkillId = '466'
$SkillSlug = 'aia-sop-to-agent-skill-compiler'
$RepoUrl = 'https://github.com/vbc-official/aia-sop-to-agent-skill-compiler.git'

$RequiredInputs = @(
    @{ Field = 'Tài liệu SOP gốc'; Detail = 'File DOCX, PDF, Notion hoặc bản ghi hướng dẫn công việc thực tế từ trưởng bộ phận.' },
    @{ Field = 'Phạm vi tự động hóa (Autonomy Level)'; Detail = 'AI chỉ tư vấn/soạn thảo (Copilot) hay được phép gọi tool/API thực thi trực tiếp (Autonomous Agent).' },
    @{ Field = 'Công cụ & Quyền hạn sẵn có'; Detail = 'Danh sách API/MCP/Tool mà Agent được phép dùng khi chạy Skill này.' },
    @{ Field = 'Các trường hợp ngoại lệ thực tế'; Detail = 'Những tình huống hay gặp ngoài quy trình chuẩn và cách chuyên gia thường xử lý.' }
)
$Checklist = @(
    'Bảng kiểm toán lỗ hổng SOP gốc (danh sách các điểm mơ hồ đã được định lượng hóa).',
    'File AI Agent Skill hoàn chỉnh (YAML frontmatter + các mục chuẩn hóa).',
    'Sơ đồ các điểm Human Approval Gate và danh sách Tool được phép gọi.',
    'Kết quả chạy thử 3 kịch bản (Chuẩn - Thiếu input - Ngoại lệ).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Chuyển đổi tài liệu SOP vận hành truyền thống thành AI Agent Skill chuẩn'
            Category = 'AI Agent, Tự động hóa & BI Dữ liệu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
