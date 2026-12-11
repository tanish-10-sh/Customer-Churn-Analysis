
$project = "C:\Users\tanis\Desktop\Project\Customer-Churn-Analysis"

Set-Location $project

while ($true) {
    Start-Sleep -Seconds 10

    $changes = git status --porcelain

    if ($changes) {
        git add .

        $message = "Auto update: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
        git commit -m $message

        if ($LASTEXITCODE -eq 0) {
            git push origin main
        }
    }
}
