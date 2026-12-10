#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"

report="${1:-static-analysis.md}"
failed=0
printf '# Результаты проверок\n\n' > "$report"

run() {
    local title=$1 output code=0
    shift
    if output=$("$@" 2>&1); then
        :
    else
        code=$?
        failed=1
    fi
    printf '\n## %s\n\n' "$title" >> "$report"
    printf 'Код возврата: %s\n\n````text\n$ %s\n%s\n````\n' \
        "$code" "$*" "$output" >> "$report"
    printf '%s: %s\n' "$title" "$code"
}

run '1. Black' black --check --diff src tests vulture_whitelist.py
run '2. Flake8' flake8 src --extend-ignore=CCR001
run '3. Когнитивная сложность' flake8 src --max-cognitive-complexity=7 --select=CCR001
run '4. Pyrefly' pyrefly check --config pyrefly.toml
run '5. Vulture' vulture src vulture_whitelist.py
run '6. Bandit' bandit -r src
run '7. Pytest' python -m pytest -q

exit "$failed"
