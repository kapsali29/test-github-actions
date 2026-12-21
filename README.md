# test-github-actions

## Local checks

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python --version
pip install --upgrade pip

cd sample-app
pip install -e ".[dev]"
ruff check . && ruff format --check . && mypy src && pytest --cov
checkov -d .
```
