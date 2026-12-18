<#
.SYNOPSIS
PowerShell runner for standalone skill repository tax-pit-annual-05qtt-finalization.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tax-pit-annual-05qtt-finalization'
)

$ErrorActionPreference = 'Stop'
$SkillId = '041'
$SkillSlug = 'tax-pit-annual-05qtt-finalization'
$RepoUrl = 'https://github.com/vbc-official/tax-pit-annual-05qtt-finalization.git'

$RequiredInputs = @(
    @{ Field = 'Tổng hợp 12 bảng lương năm'; Detail = 'Chi tiết thu nhập thực trả cả năm (từ 01/01 đến 31/12 theo thời điểm thực chi), các khoản bảo hiểm và thuế đã khấu trừ.' },
    @{ Field = 'Giấy ủy quyền quyết toán'; Detail = 'Mẫu 08/UQ-QTT-TNCN có chữ ký của các nhân viên đủ điều kiện ủy quyền.' },
    @{ Field = 'Hồ sơ người phụ thuộc'; Detail = 'Danh sách đăng ký người phụ thuộc thành công trong năm, ngày bắt đầu và kết thúc tính giảm trừ.' },
    @{ Field = 'Tờ khai 05/KK-TNCN 12 tháng/4 quý'; Detail = 'Tổng số thuế TNCN đã kê khai và đã nộp vào NSNN trong năm để đối chiếu bù trừ.' }
)
$Checklist = @(
    'Tờ khai 05/QTT-TNCN kèm đủ 3 bảng kê 05-1BK, 05-2BK, 05-3BK.',
    'Bộ Giấy ủy quyền quyết toán Mẫu 08/UQ-QTT-TNCN của nhân viên đủ điều kiện.',
    'Bảng đối chiếu 3 bên: Chi phí lương TK 334 - Tổng 05/KK-TNCN các kỳ - Quyết toán 05/QTT-TNCN.',
    'Chứng từ khấu trừ thuế TNCN điện tử đã cấp cho nhóm nhân viên tự quyết toán.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lập Quyết toán Thuế TNCN năm 05/QTT-TNCN và ủy quyền quyết toán'
            Category = 'Thuế & Kế toán Doanh nghiệp 2026'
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
