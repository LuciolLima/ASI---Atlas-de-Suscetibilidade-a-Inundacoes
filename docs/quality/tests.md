# Testes

## Visão Geral

O ASI usa **pytest** com cobertura de código via `pytest-cov`. Estrutura:

```
tests/
├── unit/
│   ├── test_state.py          # SelectionState + EventOrigin (7 testes)
│   ├── test_error_boundary.py # ErrorBoundary (planejado)
│   ├── test_metrics.py        # MetricsRegistry (planejado)
│   └── test_tracing.py        # OTEL tracing (planejado)
├── integration/
│   ├── test_data_layer.py     # DuckDB queries (planejado)
│   ├── test_api_clients.py    # IBGE/NASA/Open-Meteo (planejado)
│   └── test_etl.py            # Pipeline E2E (planejado)
└── fixtures/
    └── sample_data.parquet    # Dados de teste
```

## Configuração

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

## Execução

```bash
# Todos os testes
pytest tests/ -v

# Apenas unit
pytest tests/unit/ -v -m unit

# Apenas integração
pytest tests/integration/ -v -m integration

# Com cobertura
pytest tests/ -v --cov=src --cov-report=term-missing --cov-report=html

# Falha se coverage < 70%
pytest tests/ --cov=src --cov-fail-under=70

# Paralelo (pytest-xdist)
pytest tests/ -n auto
```

## Testes Atuais (`tests/unit/test_state.py`)

```python
"""Testes unitários para SelectionState + EventOrigin + debounce."""

import time
import pytest
from src.core.state import SelectionState, EventOrigin


def test_debounce_same_origin():
    """Updates rápidos da mesma origem COM MESMO VALOR são ignorados (debounce)."""
    state = SelectionState()
    state.update(twi_threshold=5.0, _origin=EventOrigin.USER_FILTER_CHANGE)
    time.sleep(0.05)  # 50ms < 150ms
    changed = state.update(twi_threshold=5.0, _origin=EventOrigin.USER_FILTER_CHANGE)
    assert changed is False


def test_debounce_different_values_not_ignored():
    """Updates rápidos com valores DIFERENTES não sofrem debounce."""
    state = SelectionState()
    state.update(twi_threshold=5.0, _origin=EventOrigin.USER_FILTER_CHANGE)
    time.sleep(0.05)
    changed = state.update(twi_threshold=6.0, _origin=EventOrigin.USER_FILTER_CHANGE)
    assert changed is True


def test_click_never_debounced():
    """Cliques de usuário SEMPRE passam (sem debounce)."""
    state = SelectionState()
    state.update(selected_point={"lat": 1, "lon": 2}, _origin=EventOrigin.USER_MAP_CLICK)
    time.sleep(0.05)
    changed = state.update(selected_point={"lat": 3, "lon": 4}, _origin=EventOrigin.USER_MAP_CLICK)
    assert changed is True


def test_different_origins_no_debounce():
    """Origens diferentes não sofrem debounce."""
    state = SelectionState()
    state.update(twi_threshold=5.0, _origin=EventOrigin.USER_FILTER_CHANGE)
    time.sleep(0.05)
    changed = state.update(selected_point={"lat": 1, "lon": 2}, _origin=EventOrigin.USER_MAP_CLICK)
    assert changed is True


def test_programmatic_no_debounce():
    """Updates internos (PROGRAMMATIC) não sofrem debounce."""
    state = SelectionState()
    state.update(twi_threshold=5.0, _origin=EventOrigin.PROGRAMMATIC)
    time.sleep(0.05)
    changed = state.update(twi_threshold=6.0, _origin=EventOrigin.PROGRAMMATIC)
    assert changed is True


def test_clear_selection():
    """Limpa seleção ativa."""
    state = SelectionState()
    state.update(selected_point={"lat": 1, "lon": 2}, _origin=EventOrigin.USER_MAP_CLICK)
    state.clear_selection()
    assert state.selected_point is None
    assert state.selected_points == []


def test_update_returns_changed_flag():
    """update() retorna True se mudou, False se ignorado."""
    state = SelectionState()
    assert state.update(twi_threshold=5.0, _origin=EventOrigin.USER_FILTER_CHANGE) is True
    assert state.update(twi_threshold=5.0, _origin=EventOrigin.USER_FILTER_CHANGE) is False
    assert state.update(twi_threshold=6.0, _origin=EventOrigin.USER_FILTER_CHANGE) is True
```

## Cobertura Atual

| Módulo | Testes | Cobertura | Status |
|--------|--------|-----------|--------|
| `src.core.state` | 7 | ~95% | ✅ |
| `src.core.error_boundary` | 0 | 0% | ❌ Planejado |
| `src.core.metrics` | 0 | 0% | ❌ Planejado |
| `src.core.tracing` | 0 | 0% | ❌ Planejado |
| `src.core.a11y` | 0 | 0% | ❌ Planejado |
| `src.processing.data_loader` | 0 | 0% | ❌ Planejado |
| `src.processing.data_layer` | 0 | 0% | ❌ Planejado |
| `src.api.*` | 0 | 0% | ❌ Planejado |
| `src.sigweb.*` | 0 | 0% | ❌ Planejado |

**Total**: 7 testes, cobertura global não mensurada (target ≥ 70%)

## Padrões de Teste

### 1. Fixtures Compartilhadas (`tests/conftest.py`)

```python
# tests/conftest.py
import pytest
import pandas as pd
from src.core.state import SelectionState

@pytest.fixture
def empty_state() -> SelectionState:
    return SelectionState()

@pytest.fixture
def sample_twi_df() -> pd.DataFrame:
    """DataFrame TWI mínimo para testes."""
    return pd.DataFrame({
        "latitude": [-8.28, -8.29, -8.30],
        "longitude": [-35.03, -35.04, -35.05],
        "twi": [5.0, 12.0, 18.0],
        "Classe_Risco_Cod": ["BAIXO", "ALTO", "CRITICO"],
    })
```

### 2. Parametrização

```python
@pytest.mark.parametrize("twi,expected_class", [
    (2.0, "MUITO_BAIXO"),
    (5.0, "BAIXO"),
    (9.0, "MODERADO"),
    (13.0, "ALTO"),
    (20.0, "CRITICO"),
])
def test_classify_twi(twi: float, expected_class: str):
    assert classify_twi(twi) == expected_class
```

### 3. Mock de APIs Externas

```python
from unittest.mock import patch, Mock

@patch("src.api.ibge_sidra.requests.get")
def test_ibge_client(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = [{"municipio": "Cabo", "valor": 100}]
    mock_get.return_value = mock_response
    
    client = IBGE_SIDRA_Client()
    df = client.get_table("1301", ["93"], "n6", "2604102")
    
    assert len(df) == 1
    assert df.iloc[0]["municipio"] == "Cabo"
```

### 4. Testes de Integração DuckDB

```python
def test_data_layer_spatial_query(sample_twi_df):
    from src.processing.data_layer import DataLayer
    
    dl = DataLayer()
    dl.conn.register("twi_points", sample_twi_df)
    dl.conn.execute("CREATE INDEX idx_geom ON twi_points USING RTREE (geom)")
    
    # Query buffer 500m
    result = dl.conn.execute("""
        SELECT COUNT(*) FROM twi_points
        WHERE ST_Distance(
            ST_Transform(geom, 31985),
            ST_Transform(ST_Point(-35.03, -8.28), 31985)
        ) <= 500
    """).fetchone()
    
    assert result[0] >= 1
```

## Métricas de Qualidade de Teste

| Métrica | Target | Atual |
|---------|--------|-------|
| Test coverage | ≥ 70% | N/A |
| Branch coverage | ≥ 50% | N/A |
| Mutation score | ≥ 80% | N/A |
| Flaky tests | 0 | 0 |
| Test duration (unit) | < 10s | 1.4s |
| Test duration (integration) | < 60s | N/A |

## Ferramentas Auxiliares

### pytest-cov
```bash
pytest --cov=src --cov-report=html --cov-report=term-missing
```

### pytest-mock
```bash
pip install pytest-mock
# Uso: def test_x(mocker): mocker.patch(...)
```

### hypothesis (Property-based)
```bash
pip install hypothesis
# Uso: @given(st.floats(min_value=0, max_value=100))
```

### pytest-benchmark
```bash
pip install pytest-benchmark
# Uso: def test_perf(benchmark): benchmark(fn)
```

## CI Integration

```yaml
# .github/workflows/ci.yml
test:
  runs-on: ubuntu-latest
  steps:
    - uses: actions/checkout@v4
    - uses: actions/setup-python@v5
      with: {python-version: '3.12', cache: 'pip'}
    - run: pip install -r requirements.txt -r requirements-dev.txt
    - run: pytest tests/ -v --cov=src --cov-report=xml --cov-fail-under=70
    - uses: codecov/codecov-action@v4
      with: {files: ./coverage.xml}
```

## Próximos Passos (Sprint 4)

1. **Testes `error_boundary.py`** — Context managers, decorators, fallback UI
2. **Testes `metrics.py`** — Registry, wrappers, export Prometheus/JSON
3. **Testes `tracing.py`** — Spans, decorators, baggage, metrics OTEL
4. **Testes `data_layer.py`** — Queries espaciais, índices RTREE, cache
5. **Testes `api_clients.py`** — Mock HTTP, retry, rate limit, cache, schema validation
6. **Testes `etl.py`** — Pipeline completo raw → curated → checksum
7. **Expandir coverage para ≥ 70%** — Meta Sprint 4
8. **Adicionar `pytest-benchmark`** — Regressão performance queries DuckDB