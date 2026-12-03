# Types (MyPy)

## Visão Geral

**MyPy** é o type checker estático oficial do Python. O ASI usa **strict mode** completo — todo código deve ser tipado.

## Configuração Atual

```toml
# pyproject.toml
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
module = [
  "streamlit.*", "folium.*", "streamlit_folium.*",
  "plotly.*", "plotly.express", "plotly.graph_objects",
  "sidrapy.*"
]
ignore_missing_imports = true
```

## Flags Explicadas

| Flag | Efeito |
|------|--------|
| `disallow_untyped_defs` | Erro se função não tem type hints |
| `disallow_incomplete_defs` | Erro se função tem hints parciais |
| `check_untyped_defs` | Type check corpo de funções sem hints |
| `no_implicit_optional` | `None` default não implica `Optional[T]` — deve ser explícito |
| `strict_optional` | `Optional[T]` requerido para `None` |
| `warn_return_any` | Aviso se retorna `Any` |
| `warn_unused_configs` | Aviso config não usada |

## Execução

```bash
# Comando padrão (com explicit-package-bases para resolver src/)
mypy src/ --ignore-missing-imports --explicit-package-bases

# Apenas erros (sem notes)
mypy src/ --ignore-missing-imports --explicit-package-bases --no-error-summary

# Com cache incremental (mais rápido)
mypy src/ --ignore-missing-imports --explicit-package-bases --cache-dir .mypy_cache
```

## Padrões de Tipagem no ASI

### 1. Funções com Anotações Completas

```python
def calculate_twi(flow_accumulation: float, slope_radians: float) -> float:
    """Calcula TWI = ln(a / tan(β))."""
    if slope_radians <= 0:
        return 0.0
    return math.log(flow_accumulation / math.tan(slope_radians))
```

### 2. Type Aliases para Domínio

```python
# src/core/types.py (sugerido)
from typing import NewType, Literal

Latitude = NewType("Latitude", float)
Longitude = NewType("Longitude", float)
RiskClass = Literal["MUITO_BAIXO", "BAIXO", "MODERADO", "ALTO", "CRITICO"]
TWIValue = float  # >= 0

Coordinate = tuple[Latitude, Longitude]
```

### 3. Generics em DataFrames (Pandera)

```python
from pandera.typing import DataFrame, Series

class TwiPointsSchema(pa.DataFrameModel):
    latitude: Series[float] = pa.Field(ge=-90, le=-7)
    longitude: Series[float] = pa.Field(ge=-42, le=-32)
    twi: Series[float] = pa.Field(ge=0)
    classe_risco: Series[RiskClass]

def load_twi_points() -> DataFrame[TwiPointsSchema]:
    return pd.read_parquet("data/curated/twi_points.parquet")
```

### 4. Protocols para Duck Typing

```python
from typing import Protocol

class DataLoader(Protocol):
    def load(self, path: str) -> pd.DataFrame: ...
    def validate(self, df: pd.DataFrame) -> bool: ...

def process(loader: DataLoader, path: str) -> pd.DataFrame:
    df = loader.load(path)
    assert loader.validate(df)
    return df
```

### 5. TypedDict para Dicts Estruturados

```python
from typing import TypedDict, NotRequired

class MapConfig(TypedDict):
    basemap: Literal["OSM", "CARTO_LIGHT", "CARTO_DARK", "CARTO_VOYAGER"]
    layers: dict[str, bool]
    center: tuple[float, float]
    zoom: int
    pitch: NotRequired[int]  # opcional
```

### 6. Overloads para Múltiplas Assinaturas

```python
from typing import overload

@overload
def get_layer(name: Literal["points"]) -> ScatterplotLayer: ...
@overload
def get_layer(name: Literal["heatmap"]) -> HeatmapLayer: ...
@overload
def get_layer(name: Literal["hexagon"]) -> HexagonLayer: ...

def get_layer(name: str) -> Layer:
    ...
```

## Tratamento de Bibliotecas Sem Stubs

Para bibliotecas sem type hints (`streamlit`, `folium`, `plotly`, `sidrapy`):

```toml
[[tool.mypy.overrides]]
module = ["streamlit.*", "folium.*", "plotly.*", "sidrapy.*"]
ignore_missing_imports = true
```

**Alternativa**: Criar `stubs/` local:
```
stubs/
  streamlit/
    __init__.pyi
  folium/
    __init__.pyi
```

Exemplo `stubs/streamlit/__init__.pyi`:
```python
def selectbox(label: str, options: list[Any], *, key: str, index: int = 0, ...) -> Any: ...
def slider(label: str, min_value: float, max_value: float, *, key: str, value: float = 0.0, ...) -> float: ...
```

## Erros Comuns e Soluções

| Erro | Causa | Solução |
|------|-------|---------|
| `no_implicit_optional` | `def f(x: int = None)` | `def f(x: int | None = None)` |
| `assignment` | `dict[str, str] = None` | `dict[str, str] = field(default_factory=dict)` |
| `return-value` | `return {}` tipado como `str \| int` | Ajustar retorno ou type hint |
| `attr-defined` | Acesso a attr dinâmico | `getattr(obj, "attr", default)` ou `cast()` |
| `union-attr` | Método em `T \| None` | Guard `if obj is not None:` |
| `valid-type` | `callable` como type | `Callable[..., Any]` |
| `no-redef` | Nome redefinido | Renomear ou usar `_` prefix |

## Métricas Atuais

| Métrica | Valor | Target |
|---------|-------|--------|
| Total errors | 116 | 0 |
| Files checked | 34 | 34 |
| Strict compliance | ~65% | 100% |
| `Any` usage | ~45 ocorrências | 0 |

## Arquivos com Mais Erros

1. `src/sigweb/ui/molecules/__init__.py` — 28 erros (Plotly, callable, overloads)
2. `src/sigweb/ui/atoms/__init__.py` — 15 erros (callable, undefined `v`)
3. `src/core/tracing.py` — 12 erros (OTel union types, yield types)
4. `src/core/metrics.py` — 10 erros (return types, generics)
5. `src/core/a11y.py` — 8 erros (callable, default None)

## Próximos Passos

1. **Corrigir `src/sigweb/ui/molecules/__init__.py`** — Plotly `px` import, `callable` → `Callable`, overloads
2. **Corrigir `src/core/tracing.py`** — Union types OTEL, yield types
3. **Adicionar stubs locais** para `streamlit`, `folium`, `plotly`
4. **Criar `src/core/types.py`** — Type aliases de domínio
5. **Habilitar `--warn-unreachable`** — Detecta código morto