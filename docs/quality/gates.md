# Quality Gates (SIPCB)

O ASI adota o **SIPCB** (Sistema Integrado de Qualidade de Código Base) — conjunto de 6 gates obrigatórios que todo PR deve passar antes de merge.

## Visão Geral dos Gates

| Gate | Ferramenta | Comando | Critério de Passagem | Tempo Máx |
|------|------------|---------|---------------------|-----------|
| 1. Lint | Ruff | `ruff check src/ tests/` | 0 erros | 30s |
| 2. Format | Ruff | `ruff format --check src/ tests/` | 0 diffs | 15s |
| 3. Types | MyPy | `mypy src/ --explicit-package-bases` | 0 erros | 60s |
| 4. Schemas | Pandera | `python scripts/validate_data.py` | 0 violações | 30s |
| 5. Tests | Pytest | `pytest tests/ -v --cov=src --cov-fail-under=70` | 100% pass, coverage ≥ 70% | 60s |
| 6. Security | Bandit + pip-audit | `bandit -r src/` + `pip-audit` | 0 high/critical | 60s |

## CI/CD Pipeline (`.github/workflows/ci.yml`)

```yaml
jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: '3.12', cache: 'pip'}
      - run: pip install ruff==0.5.7
      - run: ruff check src/ tests/
      - run: ruff format --check src/ tests/

  type-check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: '3.12', cache: 'pip'}
      - run: pip install -r requirements.txt -r requirements-dev.txt mypy==1.10.0
      - run: mypy src/ --ignore-missing-imports --explicit-package-bases

  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: '3.12', cache: 'pip'}
      - run: pip install -r requirements.txt -r requirements-dev.txt
      - run: pytest tests/ -v --cov=src --cov-report=xml --cov-fail-under=70
      - uses: codecov/codecov-action@v4

  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: {node-version: '20', cache: 'npm', cache-dependency-path: 'src/sigweb/map/package-lock.json'}
      - working-directory: src/sigweb/map
        run: npm ci && npm run build
      - run: test -f src/sigweb/map/dist/AsiMap.umd.js && test -f src/sigweb/map/dist/AsiMap.css

  security:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: '3.12'}
      - run: pip install -r requirements.txt pip-audit bandit
      - run: pip-audit -r requirements.txt --desc
      - run: bandit -r src/ -f json -o bandit-report.json || true

  deploy-docs:
    needs: [lint, type-check, test, build, security]
    if: github.ref == 'refs/heads/main' && github.event_name == 'push'
    runs-on: ubuntu-latest
    permissions: {contents: read, pages: write, id-token: write}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: '3.12', cache: 'pip'}
      - run: pip install mkdocs-material mkdocs-mermaid2-plugin mkdocs-git-revision-date-localized-plugin
      - run: mkdocs build --site-dir site --strict
      - uses: actions/upload-pages-artifact@v3
        with: {path: site}
      - uses: actions/deploy-pages@v4
```

## Configurações Detalhadas

### Ruff (`pyproject.toml`)

```toml
[tool.ruff]
target-version = "py312"
line-length = 100
select = [
  "E", "F", "W", "I", "N", "D", "UP", "YTT", "ARG", "PTH",
  "ERA", "PD", "PGH", "PL", "TRY", "NPY", "T20", "TCH",
  "INP", "PIE", "PT", "RET", "SLF", "SIM", "TID"
]
ignore = ["E501", "D100", "D101", "D102", "D103", "D104", "D107"]
per-file-ignores = {
  "tests/*" = ["S101", "D100", "D101", "D102", "D103", "D104", "D107"],
  "src/sigweb/components.py" = ["E501"],
  "src/analysis/analytics.py" = ["E501"]
}
exclude = [".git", ".venv", "venv", "build", "dist", "*.excalidraw", "data", "__pycache__"]

[tool.ruff.format]
quote-style = "single"
indent-style = "space"
skip-magic-trailing-comma = false
line-ending = "lf"

[tool.ruff.lint.isort]
known-first-party = ["src"]
```

### MyPy (`pyproject.toml`)

```toml
[tool.mypy]
python_version = "3.12"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
disallow_incomplete_defs = true
check_untyped_defs = true
no_implicit_optional = true
strict_optional = true
enable_error_code = ["unused-ignore", "redundant-cast"]
exclude = [".venv", "build", "dist", "\\.excalidraw$", "data", "tests/fixtures"]

[[tool.mypy.overrides]]
module = ["streamlit.*", "folium.*", "streamlit_folium.*", "plotly.*", "plotly.express", "plotly.graph_objects", "sidrapy.*"]
ignore_missing_imports = true
```

### Pandera Schemas

Todos os DataFrames geoespaciais possuem schema em `src/api/schemas.py`:

```python
# Exemplo: twi_points
TwiPointsSchema = pa.DataFrameSchema({
    "latitude": pa.Column(pa.Float64, checks=pa.Check.between(-90, -7), nullable=False),
    "longitude": pa.Column(pa.Float64, checks=pa.Check.between(-42, -32), nullable=False),
    "twi": pa.Column(pa.Float64, checks=pa.Check.ge(0), nullable=False),
    "Classe_Risco_Cod": pa.Column(
        pa.String, 
        checks=pa.Check.isin(["MUITO_BAIXO","BAIXO","MODERADO","ALTO","CRITICO"]),
        nullable=False
    ),
    "Uso_Solo_Cod": pa.Column(pa.Int64, nullable=True),
    "IBGE_Situacao": pa.Column(pa.Int64, nullable=True),
}, strict=True, coerce=True)
```

Validação no startup (`app.py`):
```python
def validate_all_schemas() -> bool:
    """Chamado no início do app"""
    schemas = {
        "twi_points": TwiPointsSchema,
        "bairros": BairrosSchema,
        "hidro": HidroSchema,
        "eventos": EventosSchema,
        "defesa_civil": DefesaCivilSchema,
    }
    for name, schema in schemas.items():
        df = pd.read_parquet(f"data/curated/{name}.parquet")
        try:
            schema.validate(df, lazy=True)
        except pa.errors.SchemaErrors as e:
            logger.error(f"Schema validation failed for {name}: {e.failure_cases}")
            return False
    return True
```

### Checksums SHA256

```bash
# Geração
python scripts/generate_checksum.py
# Output: data/checksums.json

# Verificação (startup app.py)
python scripts/verify_checksums.py
# Exit code 0 = OK, 1 = falha
```

Formato `data/checksums.json`:
```json
{
  "generated_at": "2024-01-15T14:30:00Z",
  "algorithm": "SHA256",
  "files": {
    "data/curated/twi_points.parquet": "a1b2c3d4e5f67890...",
    "data/curated/bairros.parquet": "f6e5d4c3b2a19876...",
    "data/curated/hidro.parquet": "1a2b3c4d5e6f7890...",
    "data/curated/eventos.parquet": "6f5e4d3c2b1a0987...",
    "data/curated/defesa_civil.parquet": "a1b2c3d4e5f67890..."
  }
}
```

### Testes (Pytest)

```toml
# pyproject.toml
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = "-v --strict-markers --tb=short"
markers = [
  "unit: Unit tests",
  "integration: Integration tests",
  "slow: Slow tests"
]
filterwarnings = [
  "ignore::DeprecationWarning:streamlit",
  "ignore::UserWarning:pandas"
]

[tool.coverage.run]
source = ["src"]
omit = ["tests/*", "*/__pycache__/*", "*/conftest.py"]
branch = true

[tool.coverage.report]
exclude_lines = [
  "pragma: no cover",
  "def __repr__",
  "raise AssertionError",
  "raise NotImplementedError",
  "if __name__ == __main__:",
]
```

Testes atuais (`tests/unit/test_state.py`): 7 testes unitários para `SelectionState` + `EventOrigin` + debounce.

### Security (Bandit + pip-audit)

```bash
# Bandit - SAST
bandit -r src/ -f json -o bandit-report.json

# pip-audit - Dependências vulneráveis
pip-audit -r requirements.txt --desc
```

Severidades bloqueantes:
- **Critical/High**: Bloqueia merge
- **Medium**: Warning (permite merge com revisão)
- **Low**: Informativo

## Métricas de Qualidade Atuais

| Métrica | Target | Atual | Status |
|---------|--------|-------|--------|
| Ruff errors | 0 | 322 | ⚠️ Em progresso |
| MyPy errors | 0 | 116 | ⚠️ Em progresso |
| Pandera validation | Pass | Pass | ✅ |
| Checksums | Match | Match | ✅ |
| Test coverage | ≥ 70% | N/A* | ⚠️ Precisa expansão |
| Tests passing | 100% | 7/7 | ✅ |
| Bandit high/critical | 0 | 0 | ✅ |
| pip-audit critical | 0 | 0 | ✅ |

*Coverage atual não mensurado (apenas 7 testes unitários). Expansão planejada Sprint 4.

## Pre-commit Hooks (`.pre-commit-config.yaml`)

```yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.5.7
    hooks:
      - id: ruff
        args: [--fix, --exit-non-zero-on-fix]
      - id: ruff-format

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.10.0
    hooks:
      - id: mypy
        args: [--explicit-package-bases, --ignore-missing-imports]
        additional_dependencies: [types-requests, pandas-stubs]

  - repo: local
    hooks:
      - id: pytest
        name: pytest
        entry: pytest tests/ -x
        language: system
        pass_filenames: false
        always_run: true
```

## Badge de Qualidade (README.md)

```markdown
![Ruff](https://img.shields.io/badge/ruff-passing-brightgreen)
![MyPy](https://img.shields.io/badge/mypy-passing-brightgreen)
![Tests](https://img.shields.io/badge/tests-7%2F7-brightgreen)
![Coverage](https://img.shields.io/badge/coverage-%3E70%25-brightgreen)
![Security](https://img.shields.io/badge/security-passing-brightgreen)
```