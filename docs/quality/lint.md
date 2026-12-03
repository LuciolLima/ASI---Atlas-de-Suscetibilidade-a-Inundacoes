# Lint (Ruff)

## Visão Geral

O **Ruff** substitui `flake8 + isort + black + pyupgrade + autoflake` em uma única ferramenta escrita em Rust — 10-100x mais rápido.

## Configuração Atual

```toml
# pyproject.toml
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

## Códigos Principais

| Prefixo | Ferramenta Original | Descrição |
|---------|---------------------|-----------|
| `E` / `W` | pycodestyle | Erros/avisos de estilo (PEP 8) |
| `F` | pyflakes | Erros lógicos (undef, unused) |
| `I` | isort | Ordenação de imports |
| `N` | pep8-naming | Convenções de nomenclatura |
| `D` | pydocstyle | Docstrings (PEP 257) |
| `UP` | pyupgrade | Modernização sintaxe Python |
| `YTT` | flake8-2020 | Type hints modernos |
| `ARG` | flake8-unused-arguments | Argumentos não usados |
| `PTH` | flake8-use-pathlib | pathlib vs os.path |
| `ERA` | eradicate | Código comentado |
| `PD` | pandas-vet | Boas práticas pandas |
| `PL` | pylint | Lints adicionais |
| `TRY` | tryceratops | try/except boas práticas |
| `NPY` | numpy-specific | NumPy boas práticas |
| `T20` | flake8-print | print() em produção |
| `TCH` | typechk | Type hints |
| `INP` | import-not-at-top | Imports no topo |
| `PIE` | flake8-pie | Comprehensions |
| `PT` | flake8-pytest-style | pytest style |
| `RET` | flake8-return | Return desnecessário |
| `SLF` | self-logger | logging.getLogger(__name__) |
| `SIM` | simplify | Simplificações |
| `TID` | tidy-imports | Imports não usados |

## Execução

```bash
# Check apenas
ruff check src/ tests/

# Check + auto-fix (seguro)
ruff check --fix src/ tests/

# Format check
ruff format --check src/ tests/

# Format apply
ruff format src/ tests/

# Ver regras ignoradas
ruff check --show-fixes src/
```

## Regras Específicas do Projeto

### E501 (Line too long) — Ignorado em arquivos específicos
```toml
per-file-ignores = {
  "src/sigweb/components.py" = ["E501"],
  "src/analysis/analytics.py" = ["E501"]
}
```
**Justificativa**: Strings HTML/CSS longas inline, SQL queries, docstrings técnicas.

### D100-D107 (Docstrings) — Ignorados em testes
```toml
per-file-ignores = {
  "tests/*" = ["D100", "D101", "D102", "D103", "D104", "D107"]
}
```
**Justificativa**: Testes usam nomes descritivos (`def test_debounce_same_origin`) — docstring redundante.

### S101 (assert) — Ignorado em testes
```toml
per-file-ignores = {
  "tests/*" = ["S101"]
}
```
**Justificativa**: `assert` é padrão em pytest; `pytest.raises` preferido mas nem sempre aplicável.

## Auto-fix Disponível

```bash
# Corrige ~400+ issues automaticamente
ruff check --fix src/
```

**Categorias corrigíveis**:
- `I` (isort) — ordenação imports
- `UP` (pyupgrade) — `f-strings`, `union types`, `removeprefix`, etc.
- `PTH` — `pathlib.Path` vs `os.path`
- `ARG` — prefix `_` em args não usados
- `F841` — variáveis não usadas → remoção
- `F401` — imports não usados → remoção
- `W293` — whitespace em linhas vazias
- `D400/D401/D415` — docstrings (parcial)

## Integração IDE (VS Code)

```json
// .vscode/settings.json
{
  "python.linting.enabled": true,
  "python.linting.ruffEnabled": true,
  "python.linting.ruffPath": ".venv/bin/ruff",
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.fixAll.ruff": "explicit",
    "source.organizeImports.ruff": "explicit"
  },
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff"
  }
}
```

## Pre-commit Hook

```yaml
# .pre-commit-config.yaml
- repo: https://github.com/astral-sh/ruff-pre-commit
  rev: v0.5.7
  hooks:
    - id: ruff
      args: [--fix, --exit-non-zero-on-fix]
    - id: ruff-format
```

## Métricas Atuais

| Métrica | Valor | Target |
|---------|-------|--------|
| Total errors | 322 | 0 |
| Auto-fixable | 427 (já aplicados) | N/A |
| Unsafe-fix available | 97 | Revisar manual |
| Format compliance | 100% (após fix) | 100% |
| Import sorting | 100% (após fix) | 100% |

## Próximos Passos

1. **Resolver 322 erros restantes** — Prioridade: `F821` (undefined), `ARG001` (unused args), `PLR2004` (magic values), `TRY003` (exception messages)
2. **Configurar `--unsafe-fixes` seletivo** — Para `DTZ` (timezone aware), `PD` (pandas vet)
3. **Adicionar `ruff.toml` standalone** — Para configuração mais limpa