# Helper script to prepare, commit, push a branch and (optionally) create a PR using gh
# Usage: Powershell: Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned; ./scripts/create_pr.ps1

param(
    [string]$Branch = 'feat/demo',
    [string]$CommitMessage = 'chore: add CI, Docker, README updates and frontend polish',
    [switch]$CreatePR
)

Write-Output "Repository root: $(Get-Location)"

# Ensure git is available
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Error 'git not found in PATH. Install Git and rerun this script.'
    exit 1
}

# Configure minimal git identity if not present
$gitName = git config user.name 2>$null
if (-not $gitName) {
    git config user.name "GitHub Copilot"
    Write-Output "Set git user.name to GitHub Copilot"
}
$gitEmail = git config user.email 2>$null
if (-not $gitEmail) {
    git config user.email "devnull@example.com"
    Write-Output "Set git user.email to devnull@example.com"
}

# Show status
git status --porcelain

# Commit any changes
$changes = git status --porcelain
if ($changes) {
    git add -A
    git commit -m $CommitMessage
    Write-Output "Committed changes: $CommitMessage"
} else {
    Write-Output "No changes to commit"
}

# Create and checkout branch if not already on it
$current = git rev-parse --abbrev-ref HEAD
if ($current -ne $Branch) {
    git checkout -b $Branch
    Write-Output "Created and switched to branch $Branch"
} else {
    Write-Output "Already on branch $Branch"
}

# Push branch
$remote = git remote get-url origin 2>$null
if ($LASTEXITCODE -eq 0) {
    Write-Output "Pushing to origin/$Branch..."
    git push -u origin $Branch
} else {
    Write-Output "No remote 'origin' configured. Add a remote and push manually: git remote add origin <url>"
}

# Optionally create PR using GH CLI
if ($CreatePR) {
    if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
        Write-Warning 'GitHub CLI `gh` is not installed; skipping PR creation.'
    } else {
        $title = $CommitMessage
        $bodyFile = 'pr_body.md'
        if (Test-Path $bodyFile) {
            gh pr create --title "$title" --body-file $bodyFile --base main
        } else {
            gh pr create --title "$title" --body "Auto-created PR for $Branch" --base main
        }
    }
}
