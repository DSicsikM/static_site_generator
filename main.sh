export PATH="/opt/homebrew/opt/python@3.12/libexec/bin:$PATH"
cd "$(dirname "$0")" || exit 1
python3 src/main.py
cd public && python3 -m http.server 8888