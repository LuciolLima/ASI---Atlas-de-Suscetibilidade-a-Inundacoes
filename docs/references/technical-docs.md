# Documentação Técnica

## Especificações de API

### IBGE SIDRA Client

```python
from src.api.ibge_sidra import IBGE_SIDRA_Client

client = IBGE_SIDRA_Client()

# Tabela 1301 - População residente
df = client.get_table(
    table_code="1301",
    variables=["93"],  # População
    geo_level="n6",    # Município
    geo_filter="2604102",  # Cabo de Santo Agostinho
)

# Tabela 6579 - Saneamento
df = client.get_table(
    table_code="6579",
    variables=["93", "6574", "6575"],  # Água, esgoto, lixo
    geo_level="n6",
    geo_filter="2604102",
    classifications={"11255": "all"}  # Tipo de domicílio
)
```

**Parâmetros**:
- `table_code`: Código da tabela SIDRA (string)
- `variables`: Lista de códigos de variáveis
- `geo_level`: `n1` (Brasil), `n3` (Estado), `n6` (Município), `n7` (Distrito), `n9` (Setor)
- `geo_filter`: Código(s) geográfico(s) (string ou lista)
- `classifications`: Dict {classificação: categorias}
- `cache_ttl`: TTL cache em segundos (default 86400)

### NASA POWER Client

```python
from src.api.nasa_power import NASA_POWER_Client

client = NASA_POWER_Client()

df = client.get_point_timeseries(
    latitude=-8.28,
    longitude=-35.03,
    parameters=[
        "T2M", "T2M_MAX", "T2M_MIN",
        "PRECTOT", "PRECTOTCORR",
        "WS2M", "WS10M",
        "RH2M", "QV2M",
        "PS", "ALLSKY_SFC_SW_DWN"
    ],
    start_date="2020-01-01",
    end_date="2024-12-31",
    community="AG",  # Agroclimatologia
)
```

**Parâmetros**:
- `latitude`, `longitude`: WGS84 decimal
- `parameters`: Lista de códigos NASA POWER (AG community)
- `start_date`, `end_date`: ISO 8601 (YYYY-MM-DD)
- `community`: `AG` (Agro), `SB` (Sustainable Buildings), `RE` (Renewable Energy)
- `temporal_average`: `DAILY`, `INTERANNUAL`, `CLIMATOLOGY`

### Open-Meteo Client

```python
from src.api.open_meteo import OpenMeteo_Client

client = OpenMeteo_Client()

result = client.get_forecast(
    latitude=-8.28,
    longitude=-35.03,
    hourly=[
        "temperature_2m", "precipitation",
        "wind_speed_10m", "relative_humidity_2m",
        "wind_gusts_10m", "uv_index"
    ],
    daily=[
        "temperature_2m_max", "temperature_2m_min",
        "precipitation_sum", "uv_index_max",
        "wind_speed_10m_max", "sunrise", "sunset"
    ],
    past_days=7,
    forecast_days=7,
    models=["ecmwf_ifs025", "gfs_global"],
    timezone="America/Recife",
)
```

**Retorno**: `dict` com chaves `hourly` (DataFrame), `daily` (DataFrame), `metadata` (dict)

## Configuração de Ambiente

### Variáveis de Ambiente (`.env`)

```bash
# API Keys (opcional - a maioria é pública)
IBGE_SIDRA_API_KEY=
NASA_POWER_API_KEY=
OPEN_METEO_API_KEY=

# Configurações de Cache
DATA_CACHE_TTL_HOURS=24
API_CACHE_TTL_HOURS=1
OPEN_METEO_CACHE_TTL_HOURS=1

# Timeouts
REQUEST_TIMEOUT_SECONDS=30
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_HEADLESS=true

# Observabilidade
OTEL_EXPORTER_OTLP_ENDPOINT=http://otel-collector:4317
PROMETHEUS_METRICS_PORT=9090
GRAFANA_URL=http://grafana:3000

# Logging
LOG_LEVEL=INFO
LOG_FORMAT=json
```

### Docker Compose (Observabilidade)

```yaml
# docker-compose.observability.yml
version: "3.8"
services:
  prometheus:
    image: prom/prometheus:v2.47
    ports: ["9090:9090"]
    volumes: [./monitoring/prometheus:/etc/prometheus]
  
  grafana:
    image: grafana/grafana:10.1
    ports: ["3000:3000"]
    volumes: [./monitoring/grafana:/etc/grafana/provisioning]
    environment: [GF_SECURITY_ADMIN_PASSWORD=admin]
  
  tempo:
    image: grafana/tempo:2.3
    ports: ["3200:3200", "9096:9096"]
  
  loki:
    image: grafana/loki:2.9
    ports: ["3100:3100"]
  
  pyroscope:
    image: grafana/pyroscope:1.4
    ports: ["4040:4040"]
  
  alertmanager:
    image: prom/alertmanager:v0.26
    ports: ["9093:9093"]
  
  otel-collector:
    image: otel/opentelemetry-collector-contrib:0.100
    ports: ["4317:4317", "4318:4318", "8888:8888"]
    volumes: [./monitoring/otel-collector-config.yaml:/etc/otel/config.yaml]
```

## Scripts de Utilidade

### Validação de Dados
```bash
# Valida schemas Pandera
python scripts/validate_data.py

# Gera checksums SHA256
python scripts/generate_checksum.py

# Verifica checksums
python scripts/verify_checksums.py

# Conversão raw → curated (Parquet)
python scripts/convert_to_parquet.py

# Benchmark performance
python scripts/benchmark.py
```

### Deploy

```bash
# Build React Map
cd src/sigweb/map && npm run build

# Build MkDocs
mkdocs build --site-dir site --strict

# Deploy GitHub Pages (via Actions)
# Automático: push to main
```

## Estrutura de Dados Curated

```
data/curated/
├── twi_points.parquet          # 12.847 pontos TWI + atributos
├── bairros.parquet             # 48 bairros Cabo (polígonos)
├── hidro.parquet               # Hidrografia PE (linhas)
├── eventos.parquet             # Histórico inundações (pontos)
├── defesa_civil.parquet        # Defesa Civil PE (pontos + danos)
└── checksums.json              # SHA256 de todos arquivos
```

### Schema `twi_points.parquet`

| Coluna | Tipo | Descrição |
|--------|------|-----------|
| `latitude` | float64 | WGS84 lat (-8.4 a -8.1) |
| `longitude` | float64 | WGS84 lon (-35.2 a -34.8) |
| `twi` | float64 | Topographic Wetness Index (≥0) |
| `Classe_Risco_Cod` | string | MUITO_BAIXO/BAIXO/MODERADO/ALTO/CRITICO |
| `Classe_Risco_Label` | string | Rótulo legível |
| `Uso_Solo_Cod` | int64 | Código MapBiomas (3, 9, 15, 21, 24, 25, 33) |
| `Uso_Solo_Desc` | string | Descrição uso do solo |
| `IBGE_Situacao` | int64 | Código situação IBGE (1,2,8,9) |
| `IBGE_Situacao_Desc` | string | Descrição situação |
| `geom` | geometry | Ponto WKB (EPSG:4326) |

## Configuração VS Code

```json
// .vscode/settings.json
{
  "python.defaultInterpreterPath": ".venv/bin/python",
  "python.linting.enabled": true,
  "python.linting.ruffEnabled": true,
  "python.linting.mypyEnabled": true,
  "python.linting.mypyArgs": ["--explicit-package-bases", "--ignore-missing-imports"],
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.fixAll.ruff": "explicit",
    "source.organizeImports.ruff": "explicit"
  },
  "editor.defaultFormatter": "charliermarsh.ruff",
  "[python]": {
    "editor.tabSize": 4,
    "editor.insertSpaces": true
  },
  "files.exclude": {
    "**/__pycache__": true,
    "**/.pytest_cache": true,
    "**/.mypy_cache": true,
    "**/data": true,
    "**/site": true
  }
}
```

## Extensões Recomendadas

| Extensão | ID | Descrição |
|----------|-----|-----------|
| Ruff | `charliermarsh.ruff` | Lint/format rápido |
| MyPy | `ms-python.mypy-type-checker` | Type checking inline |
| Pylance | `ms-python.vscode-pylance` | IntelliSense avançado |
| Python Test Explorer | `ms-python.python` | Testes inline |
| Markdown All in One | `yzhang.markdown-all-in-one` | Docs MkDocs |
| YAML | `redhat.vscode-yaml` | Config YAML |
| Docker | `ms-azuretools.vscode-docker` | Docker compose |
| GitLens | `eamodio.gitlens` | Git histórico |