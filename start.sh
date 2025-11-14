#!/usr/bin/env bash

BACKEND_PID=""

cleanup() {
    echo ""
    echo "Encerrando..."
    
    if command -v fuser > /dev/null 2>&1; then
        fuser -k 3002/tcp 2>/dev/null || true
    fi
    
    if [ -n "$BACKEND_PID" ]; then
        kill -TERM $BACKEND_PID 2>/dev/null || true
        wait $BACKEND_PID 2>/dev/null || true
    fi
    
    return 0
}
trap 'cleanup' SIGINT SIGTERM

if command -v fuser > /dev/null 2>&1; then
    fuser -k 3002/tcp 2>/dev/null || true
fi

echo ""

# Caminhos
VENV_DIR=".venv"
REQUIREMENTS_FILE="requirements.txt"

# --- BACKEND SETUP ---
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment (.venv)..."
    python3 -m venv "$VENV_DIR"
    "$VENV_DIR/bin/pip" install -r "$REQUIREMENTS_FILE"
fi

source "$VENV_DIR/bin/activate"
uvicorn main:app --host 0.0.0.0 --port 3002 --log-level warning &
BACKEND_PID=$!
wait $BACKEND_PID || true
