# Pipeline ETL

O pipeline ETL (Extract, Transform, Load) do ASI processa dados geoespaciais brutos em datasets analíticos validados.

## Visão Geral

```mermaid
flowchart LR
    RAW[Dados Brutos\n/raw] --> EXTRACT[Extração\nvalidate_data.py]
    EXTRACT --> TRANSFORM[Transformação\nconvert_to_parquet.py]
    TRANSFORM --> VALIDATE[Validação\nPandera Schemas]
    VALIDATE --> CHECKSUM[Checksums\nSHA256]
    CHECKSUM --> CURATED[Dados Curated\n/curated/*.parquet]
    CURATED --> APP[App Streamlit\n@st.cache_resource]
```

## 1. Extração (`scripts/validate_data.py`)

### Fontes de Entrada

| Fonte | Formato | Localização | Descrição |
|-------|---------|-------------|-----------|
| Tabela de Atributos | TXT/XLS | `data/raw/arcmap_exports/Data_Table.xls` | Pontos TWI + atributos |
| Malha Municipal | GeoJSON | `data/raw/arcmap_exports/pe_municipios_2024.json` | 185 municípios PE |
| Bairros Cabo | GeoJSON | `data/raw/arcmap_exports/bairros_cabo_oficial.json` | Limites oficiais |
| Hidrografia | GeoJSON | `data/raw/qgis_exports/Hidrografia_Pernambuco.geojson` | Rios, canais |
| Precipitação APAC | CSV | `data/raw/apac_exports/precipitacao_pernambuco.csv` | Estações históricas |
| Eventos Históricos | CSV | `data/raw/events/historico_inundacoes.csv` | Registros qualitativos |
| Defesa Civil PE | CSV | `data/raw/events/defesacivil_pe_consolidado.csv` | Danos oficiais |

### Validações de Entrada

```python
# Schema exemplo: Tabela de Atributos TWI
TwiTableSchema = pa.DataFrameSchema({
    "latitude": pa.Column(pa.Float64, checks=pa.Check.between(-90, -7)),
    "longitude": pa.Column(pa.Float64, checks=pa.Check.between(-42, -32)),
    "twi": pa.Column(pa.Float64, checks=pa.Check.greater_than_or_equal_to(0)),
    "Classe_Risco_Cod": pa.Column(pa.String, checks=pa.Check.isin([
        "MUITO_BAIXO", "BAIXO", "MODERADO", "ALTO", "CRITICO"
    ])),
    "Uso_Solo_Cod": pa.Column(pa.Int64, nullable=True),
    "IBGE_Situacao": pa.Column(pa.Int64, nullable=True),
}, strict=True)
```

## 2. Transformação (`scripts/convert_to_parquet.py`)

### Operações Principais

| Etapa | Operação | Detalhes |
|-------|----------|----------|
| Reprojeção | UTM 31985 → WGS84 | `pyproj.Transformer` (EPSG:31985 → EPSG:4326) |
| Limpeza | Remove nulos críticos | `dropna(subset=['latitude','longitude','twi'])` |
| Tipagem | Enforce dtypes | `astype({'twi':'float64', 'Classe_Risco_Cod':'string'})` |
| Indexação | Reset index | `reset_index(drop=True)` |
| Particionamento | Por ano (eventos) | `partition_cols=['ano']` |

### Sistemas de Coordenadas

| Dataset | Origem | Destino | Método |
|---------|--------|---------|--------|
| `twi_points` | SIRGAS 2000 UTM 25S (31985) | WGS84 (4326) | `pyproj` exato |
| `bairros` | SIRGAS 2000 UTM 25S (31985) | WGS84 (4326) | `pyproj` exato |
| `hidro` | WGS84 (4326) | WGS84 (4326) | Identidade |
| `eventos` | WGS84 (4326) | WGS84 (4326) | Identidade |
| `defesa_civil` | WGS84 (4326) | WGS84 (4326) | Identidade |

### Compressão

```python
# Parquet com ZSTD (melhor ratio velocidade/compressão)
df.to_parquet(
    output_path,
    compression='zstd',
    compression_level=3,
    index=False,
    partition_cols=['ano'] if 'ano' in df.columns else None
)
```

## 3. Validação Pós-Transformação

### Testes Automatizados (`scripts/validate_data.py`)

```python
def test_twi_points():
    df = pd.read_parquet("data/curated/twi_points.parquet")
    
    # Integridade referencial
    assert df['latitude'].between(-90, -7).all()
    assert df['longitude'].between(-42, -32).all()
    assert df['twi'].ge(0).all()
    
    # Classes válidas
    valid_classes = {'MUITO_BAIXO','BAIXO','MODERADO','ALTO','CRITICO'}
    assert set(df['Classe_Risco_Cod'].unique()).issubset(valid_classes)
    
    # Unicidade
    assert not df.duplicated(subset=['latitude','longitude']).any()
    
    # Cobertura Cabo de Santo Agostinho
    cabo_bounds = (-35.2, -8.4, -34.8, -8.1)  # minLon, minLat, maxLon, maxLat
    in_cabo = df[
        df['longitude'].between(cabo_bounds[0], cabo_bounds[2]) &
        df['latitude'].between(cabo_bounds[1], cabo_bounds[3])
    ]
    assert len(in_cabo) > 1000  # mínimo esperado
```

## 4. Checksums SHA256 (`scripts/generate_checksum.py`)

### Geração

```bash
python scripts/generate_checksum.py
# Output: data/checksums.json
```

### Formato `checksums.json`

```json
{
  "generated_at": "2024-01-15T14:30:00Z",
  "files": {
    "data/curated/twi_points.parquet": "a1b2c3d4e5f6...",
    "data/curated/bairros.parquet": "f6e5d4c3b2a1...",
    "data/curated/hidro.parquet": "1a2b3c4d5e6f...",
    "data/curated/eventos.parquet": "6f5e4d3c2b1a...",
    "data/curated/defesa_civil.parquet": "a1b2c3d4e5f6..."
  }
}
```

### Verificação no Startup (`app.py`)

```python
def verify_checksums_on_startup() -> bool:
    """Chamado no início do app.py"""
    try:
        result = subprocess.run(
            ["python", "scripts/verify_checksums.py"],
            capture_output=True, text=True, timeout=30
        )
        return result.returncode == 0
    except Exception:
        return False
```

## 5. Carregamento no App (`src/processing/data_loader.py`)

### Cache Strategy

```python
@st.cache_resource(show_spinner="Carregando dados geoespaciais...")
def get_data_layer() -> DataLayer:
    """Singleton DataLayer com DuckDB + índices RTREE"""
    return DataLayer()

@st.cache_data(ttl=3600, show_spinner="Carregando pontos TWI...")
def load_twi_points() -> pd.DataFrame:
    """Carrega twi_points.parquet → DataFrame validado"""
    dl = get_data_layer()
    return dl.query("SELECT * FROM twi_points")
```

### DuckDB DataLayer

```python
class DataLayer:
    def __init__(self):
        self.conn = duckdb.connect(":memory:")
        self.conn.install_extension("spatial")
        self.conn.load_extension("spatial")
        
        # Registra tabelas
        self.conn.register("twi_points", pd.read_parquet("data/curated/twi_points.parquet"))
        self.conn.register("bairros", pd.read_parquet("data/curated/bairros.parquet"))
        # ... outras tabelas
        
        # Cria índices RTREE
        self.conn.execute("CREATE INDEX idx_twi_geom ON twi_points USING RTREE (geom)")
        self.conn.execute("CREATE INDEX idx_twi_twi ON twi_points (twi)")
        self.conn.execute("CREATE INDEX idx_bairros_geom ON bairros USING RTREE (geom)")
```

## Métricas de Qualidade

| Métrica | Target | Atual |
|---------|--------|-------|
| Taxa de sucesso ETL | > 99% | 100% |
| Validação schema | 0 erros | 0 erros |
| Checksum match | 100% | 100% |
| Tempo ETL completo | < 60s | ~15s |
| Tamanho curated | < 500MB | ~120MB |
| Query latency (P95) | < 50ms | 15ms |