# Requisitos do Sistema

## Requisitos Mínimos

| Requisito | Mínimo | Recomendado |
|-----------|--------|-------------|
| **OS** | Windows 10 (64-bit) | Windows 11 (64-bit) |
| **Python** | 3.12+ | 3.12+ |
| **RAM** | 4 GB | 8 GB |
| **Disco** | 500 MB livres | 1 GB livres |
| **Internet** | Necessária no 1º run | Necessária no 1º run |
| **Navegador** | Chrome/Firefox/Edge recentes | Chrome/Firefox/Edge recentes |

## Dependências Python

```text
# requirements.txt
streamlit>=1.35.0
streamlit-folium>=0.20.0
folium>=0.16.0
pyproj>=3.6.0
geopy>=2.4.0
pandas>=2.2.0
plotly>=5.22.0
requests>=2.31.0
sidrapy>=0.1.4
gdown>=4.7.1
```

## Dependências de Desenvolvimento

```text
# requirements-dev.txt
pytest>=8.0
pytest-cov>=4.1
ruff>=0.5.0
mypy>=1.10
pandas-stubs>=2.2
types-requests>=2.31
pandera>=0.19
icontract>=2.7
```

## Dependências Node.js (React Map)

```json
// src/sigweb/map/package.json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "@deck.gl/react": "^8.9.0",
    "@deck.gl/layers": "^8.9.0",
    "@deck.gl/aggregation-layers": "^8.9.0",
    "maplibre-gl": "^4.7.0"
  },
  "devDependencies": {
    "vite": "^5.0.0",
    "@vitejs/plugin-react": "^4.2.0",
    "typescript": "^5.3.0"
  }
}
```

## Ambiente de Desenvolvimento

### VS Code (Recomendado)
```json
// .vscode/settings.json
{
  "python.defaultInterpreterPath": ".venv/bin/python",
  "python.linting.enabled": true,
  "python.linting.ruffEnabled": true,
  "python.linting.mypyEnabled": true,
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.fixAll.ruff": "explicit"
  }
}
```

### DevContainer (Opcional)
```dockerfile
# .devcontainer/Dockerfile
FROM mcr.microsoft.com/devcontainers/python:3.12-bookworm
RUN pip install --no-cache-dir -r requirements.txt -r requirements-dev.txt
```

## Verificação de Instalação

```bash
# Verificar Python
python --version
# Python 3.12.x

# Verificar dependências
pip list | grep -E "streamlit|folium|pyproj|pandas|plotly|duckdb|polars"

# Verificar Ruff
ruff --version

# Verificar MyPy
mypy --version

# Verificar Node (para React Map)
node --version
npm --version
```

## Problemas Comuns

### Python 3.11 vs 3.12
O projeto requer **Python 3.12+** (type hints modernos, `tomllib` nativo). Se estiver em 3.11:
```bash
# Windows: baixar installer em python.org
# Ou usar pyenv-win / conda
conda create -n asi python=3.12
conda activate asi
```

### Permissões Windows (Execution Policy)
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Cache Pip Corrompido
```bash
pip cache purge
pip install --no-cache-dir -r requirements.txt
```
