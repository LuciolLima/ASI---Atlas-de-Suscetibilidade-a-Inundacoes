# Filtros Espaciais

Os filtros permitem recortar e refinar a visualização e análise dos dados geoespaciais.

## Filtros Disponíveis

### 1. Recorte por Bairro
- **Tipo**: Selectbox (single select)
- **Opções**: "Todos" + lista de bairros do Cabo de Santo Agostinho
- **Fonte**: `data/curated/bairros.geojson` (propriedade `nome`)
- **Efeito**: Aplica `ST_Intersects` entre geometria do bairro e pontos TWI
- **Performance**: Índice RTREE no DuckDB → sub-ms

### 2. Limiar TWI Mínimo
- **Tipo**: Slider contínuo (float)
- **Range**: 0.0 – 20.0
- **Default**: 0.0 (sem filtro)
- **Efeito**: `WHERE twi >= threshold`
- **Uso**: Foco em áreas de suscetibilidade específica

### 3. Janela Temporal (Eventos Históricos)
- **Tipo**: Range slider (inteiro)
- **Range**: 2000 – 2030
- **Default**: (2000, 2030)
- **Efeito**: Filtra `historico_inundacoes` e `defesacivil_pe_consolidado` por ano
- **Campos**: `data` (historico) / `periodo` (defesa civil)

### 4. Camadas Ativas (Checkboxes)
| Camada | Key | Default |
|--------|-----|---------|
| Pontos TWI | `points` | ✓ |
| Heatmap | `heatmap` | ✗ |
| Hexágonos 3D | `hexagon` | ✗ |
| Bairros | `bairros` | ✗ |
| Hidrografia | `hidro` | ✗ |
| Eventos Históricos | `eventos` | ✗ |
| Defesa Civil | `defesa_civil` | ✗ |

## Estado dos Filtros

Os filtros são persistidos no `SelectionState` (state machine):

```python
# src/core/state.py
class SelectionState:
    twi_threshold: float = 0.0
    selected_bairro: str = "Todos"
    active_layers: set = field(default_factory=lambda: {"points"})
    time_range: tuple[int, int] = (2000, 2030)
```

### Debounce Inteligente
- **Origem**: `EventOrigin.USER_FILTER_CHANGE`
- **Janela**: 150ms
- **Regra**: Mesmo valor + mesma origem + dentro da janela = ignorado
- **Exceção**: Valores diferentes sempre processam

## Query Espacial (DuckDB)

```sql
-- Exemplo: Filtro por bairro + TWI mínimo
SELECT *
FROM twi_points
WHERE twi >= ?
  AND ST_Intersects(geom, ST_GeomFromGeoJSON(?))
  AND ST_Transform(geom, 31985) IS NOT NULL
```

- Coordenadas WGS84 (EPSG:4326) → UTM 31985 para ops espaciais
- Índices RTREE em `geom` e `twi`
- Preparação de statement reutilizável

## Limpar Filtros

Botão "Limpar filtros" na sidebar:
- Reset `twi_threshold` → 0.0
- Reset `selected_bairro` → "Todos"
- Reset `time_range` → (2000, 2030)
- Mantém `active_layers` (preferência de UI)

Dispara `EventOrigin.USER_FILTER_CHANGE` com novos valores.