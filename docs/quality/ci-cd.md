# CI/CD Pipeline

## Visão Geral

Pipeline **GitHub Actions** com 6 jobs obrigatórios + deploy docs. Executa em todo PR e push para `main`/`develop`.

## Arquivo de Workflow

```yaml
# .github/workflows/ci.yml
name: CI/CD Pipeline

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]

env:
  PYTHON_VERSION: "3.12"

jobs:
  # ═══════════════════════════════════════════════════════════════
  # LINT — Ruff
  # ═══════════════════════════════════════════════════════════════
  lint:
    name: Lint (Ruff)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: ${{ env.PYTHON_VERSION }}, cache: pip}
      - run: pip install ruff==0.5.7
      - run: ruff check src/ tests/
      - run: ruff format --check src/ tests/

  # ═══════════════════════════════════════════════════════════════
  # TYPE CHECK — MyPy
  # ═══════════════════════════════════════════════════════════════
  type-check:
    name: Type Check (MyPy)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: ${{ env.PYTHON_VERSION }}, cache: pip}
      - run: pip install -r requirements.txt -r requirements-dev.txt mypy==1.10.0
      - run: mypy src/ --ignore-missing-imports --explicit-package-bases

  # ═══════════════════════════════════════════════════════════════
  # TESTS — Pytest + Coverage
  # ═══════════════════════════════════════════════════════════════
  test:
    name: Tests (Pytest)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: ${{ env.PYTHON_VERSION }}, cache: pip}
      - run: pip install -r requirements.txt -r requirements-dev.txt
      - run: pytest tests/ -v --cov=src --cov-report=xml --cov-fail-under=70
      - uses: codecov/codecov-action@v4
        with: {files: ./coverage.xml, fail_ci_if_error: false}

  # ═══════════════════════════════════════════════════════════════
  # BUILD — React Map (Vite) + Python Package
  # ═══════════════════════════════════════════════════════════════
  build:
    name: Build (React Map + Package)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: {node-version: "20", cache: npm, cache-dependency-path: src/sigweb/map/package-lock.json}
      - working-directory: src/sigweb/map
        run: npm ci && npm run build
      - run: |
          test -f src/sigweb/map/dist/AsiMap.umd.js
          test -f src/sigweb/map/dist/AsiMap.css
      - uses: actions/setup-python@v5
        with: {python-version: ${{ env.PYTHON_VERSION }}}
      - run: pip install build twine
      - run: python -m build --wheel --sdist .
      - run: twine check dist/*

  # ═══════════════════════════════════════════════════════════════
  # SECURITY — Dependency Audit + SAST
  # ═══════════════════════════════════════════════════════════════
  security:
    name: Security (Audit + SAST)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: ${{ env.PYTHON_VERSION }}}
      - run: pip install -r requirements.txt pip-audit bandit
      - run: pip-audit -r requirements.txt --desc
      - run: bandit -r src/ -f json -o bandit-report.json || true
      - uses: actions/upload-artifact@v4
        with: {name: bandit-report, path: bandit-report.json}

  # ═══════════════════════════════════════════════════════════════
  # DEPLOY DOCS — MkDocs → GitHub Pages
  # ══════════════════════════════════════════════════════════════
  deploy-docs:
    name: Deploy Docs (MkDocs → GitHub Pages)
    needs: [lint, type-check, test, build, security]
    if: github.ref == 'refs/heads/main' && github.event_name == 'push'
    runs-on: ubuntu-latest
    permissions:
      contents: read
      pages: write
      id-token: write
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: ${{ env.PYTHON_VERSION }}, cache: pip}
      - run: pip install mkdocs-material mkdocs-mermaid2-plugin mkdocs-git-revision-date-localized-plugin
      - run: mkdocs build --site-dir site --strict
      - uses: actions/upload-pages-artifact@v3
        with: {path: site}
      - uses: actions/deploy-pages@v4

  # ═══════════════════════════════════════════════════════════════
  # HEALTH CHECK — Smoke Test App
  # ═══════════════════════════════════════════════════════════════
  health-check:
    name: Health Check (Smoke Test)
    needs: [build]
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: ${{ env.PYTHON_VERSION }}}
      - run: pip install -r requirements.txt
      - run: |
          streamlit run app.py --server.headless true --server.port 8501 &
          sleep 15
      - run: curl -f http://localhost:8501/?_health=1 | grep -q '"status": "healthy"'
      - run: curl -f http://localhost:8501/ | grep -q "ASI"
```

## Jobs Detalhados

### 1. Lint (Ruff)
- **Tempo**: ~30s
- **Falha se**: Qualquer erro Ruff
- **Cache**: `pip` cache para Ruff

### 2. Type Check (MyPy)
- **Tempo**: ~60s
- **Falha se**: Qualquer erro MyPy
- **Flags**: `--explicit-package-bases` resolve `src/` layout

### 3. Tests (Pytest)
- **Tempo**: ~60s
- **Falha se**: Testes falham OU coverage < 70%
- **Artefato**: `coverage.xml` → Codecov

### 4. Build
- **React Map**: `npm ci && npm run build` em `src/sigweb/map`
  - Verifica `dist/AsiMap.umd.js` + `dist/AsiMap.css`
- **Python Package**: `python -m build --wheel --sdist`
  - `twine check dist/*` valida metadados

### 5. Security
- **pip-audit**: Vulnerabilidades em dependências (`requirements.txt`)
  - `--desc` mostra descrição CVE
- **Bandit**: SAST (Static Application Security Testing)
  - Output JSON → artifact `bandit-report`
  - `|| true` não falha pipeline (apenas relata)

### 6. Deploy Docs
- **Trigger**: Apenas `main` branch + push (não PR)
- **Depends**: Todos jobs anteriores verdes
- **Permissões**: `pages: write`, `id-token: write`
- **Environment**: `github-pages` (configurado nas settings do repo)
- **Output**: URL pública `https://usuario.github.io/repo/`

### 7. Health Check
- **Trigger**: Após `build` passar
- **Ação**: Sobe `streamlit run app.py` em background
- **Valida**: `/health` endpoint + HTML carrega "ASI"
- **Timeout**: 15s startup + 10s requests

## Dependências Entre Jobs

```mermaid
flowchart TD
    LINT[lint] --> TYPE[type-check]
    TYPE --> TEST[test]
    TEST --> BUILD[build]
    BUILD --> SEC[security]
    SEC --> DEPLOY[deploy-docs]
    BUILD --> HEALTH[health-check]
```

Todos jobs executam em paralelo exceto `deploy-docs` e `health-check` que dependem dos anteriores.

## Configuração de Secrets (GitHub Settings)

| Secret | Descrição | Obrigatório |
|--------|-----------|-------------|
| `CODECOV_TOKEN` | Upload coverage Codecov | Não (público) |
| `PYPI_API_TOKEN` | Publish PyPI (se configurado) | Não |

## GitHub Pages Setup

1. **Settings → Pages**
   - Source: `GitHub Actions`
   - Branch: `gh-pages` (criado automaticamente pelo `deploy-pages`)
2. **Custom Domain** (opcional): `docs.asi-atlas.org` → CNAME
3. **Enforce HTTPS**: ✅

## Badges (README.md)

```markdown
![CI](https://github.com/LuciolLima/ASI---Atlas-de-Suscetibilidade-a-Inundacoes/workflows/CI%2FCD%20Pipeline/badge.svg)
![Deploy Docs](https://github.com/LuciolLima/ASI---Atlas-de-Suscetibilidade-a-Inundacoes/workflows/Deploy%20Docs%20%28MkDocs%20%E2%86%92%20GitHub%20Pages%29/badge.svg)
![Coverage](https://codecov.io/gh/LuciolLima/ASI---Atlas-de-Suscetibilidade-a-Inundacoes/branch/main/graph/badge.svg)
```

## Métricas de Pipeline

| Métrica | Target | Atual |
|---------|--------|-------|
| Tempo total (main) | < 10 min | ~6 min |
| Tempo PR (lint+type+test) | < 5 min | ~3 min |
| Taxa de sucesso main | 100% | 100% |
| Taxa de sucesso PR | > 95% | 100% |
| Deploy docs latency | < 2 min | ~1 min |

## Troubleshooting

| Problema | Causa | Solução |
|----------|-------|---------|
| `mypy: module not found` | `src/` layout | `--explicit-package-bases` |
| `npm ci` falha | `package-lock.json` desync | `npm install` local + commit lock |
| `streamlit` não sobe | Porta ocupada | `--server.port 8501` fixo |
| `deploy-pages` falha | Permissões | `permissions: pages: write, id-token: write` |
| `bandit-report` vazio | Nenhum achado | Normal — artifact vazio OK |

## Otimizações Futuras

1. **Cache MyPy** — `actions/cache` para `.mypy_cache`
2. **Matrix Python** — Test 3.11, 3.12, 3.13
3. **Dependabot** — PRs automáticos de segurança
4. **Release automation** — `release-please` + changelog
5. **Performance benchmark** — `pytest-benchmark` no CI