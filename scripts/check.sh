#!/usr/bin/env bash
set -euo pipefail

report=${1:-static-analysis-report.md}
export NO_COLOR=1

{
    printf '# Результаты проверок\n\n'
    printf 'Среда запуска\n\n%s\n' '```text'
    python --version
    java -version
    printf '%s\n' '```'
} > "$report" 2>&1

check() {
    local title=$1 status
    shift
    {
        printf '\n## %s\n\n' "$title"
        printf '%s\n' '```text'
        printf '$'
        printf ' %q' "$@"
        printf '\n'
    } >> "$report"
    if "$@" 2>&1 | tee -a "$report"; then
        status=0
    else
        status=$?
    fi
    printf '\n%s\n\nКод возврата `%s`.\n' '```' "$status" >> "$report"
    return "$status"
}

check '1. Black' black --check --diff src tests vulture_whitelist.py
check '2. Flake8' flake8 src --extend-ignore=CCR001
check '3. Когнитивная сложность' flake8 src --select=CCR001 --max-cognitive-complexity=7
check '4. Pyrefly' pyrefly check --config pyrefly.toml
check '5. Vulture' vulture src vulture_whitelist.py
check '6. Bandit' bandit -r src
check '7. Pytest' python -m pytest -q
