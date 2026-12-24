#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")" || exit 1
if [[ -f .env ]]; then
    set -a
    source ./.env
    set +a
fi

python=${PYTHON:-python3}

install_requirements() {
    if [[ ! -f requirements.txt ]]; then
        echo "" > requirements.txt
        echo "Файл requirements.txt создан"
    fi
    if [[ ! -d .venv ]]; then
        ${python} -m venv .venv
    fi
    source .venv/bin/activate
    ${python} -m pip install --upgrade pip
    ${python} -m pip install -r requirements.txt
}

run_test() {
    if [[ -f tests/test_main.py ]]; then
        ${python} -m pytest -v tests/test_main.py
    else
        echo "Файл tests/test_main.py не найден."
        exit 1
    fi
}

run_app() {
    if [[ -f src/main.py ]]; then
        ${python} src/main.py
    else
        echo "Файл src/main.py не найден."
        exit 1
    fi
}

if [[ "${DEV:--false}" == true ]]; then
    echo "Режим разработки включен"
    case "${1:-help}" in
        req) install_requirements ;;
        test) run_test ;;
        run) run_app;;
        *) echo "Команды: req, test, run" ;;
    esac
else
    echo "Режим разработки выключен"
    install_requirements && run_test && run_app;
fi