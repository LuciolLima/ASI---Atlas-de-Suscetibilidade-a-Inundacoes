# Open-Meteo API

Cliente para Open-Meteo — nowcasting e forecast meteorológico de alta resolução.

## Endpoints

| Endpoint | Descrição |
|----------|-----------|
| `https://api.open-meteo.com/v1/forecast` | Forecast 7 dias + histórico 7 dias |
| `https://api.open-meteo.com/v1/forecast` | Ensemble models (ECMWF, GFS, ICON, etc.) |
| `https://archive-api.open-meteo.com/v1/archive` | Histórico climático (1940+) |

## Parâmetros Principais (Forecast)

| Parâmetro | Descrição | Exemplo |
|-----------|-----------|---------|
| `latitude` | Latitude WGS84 | `-8.28` |
| `longitude` | Longitude WGS84 | `-35.03` |
| `hourly` | Variáveis horárias (csv) | `temperature_2m,precipitation,wind_speed_10m` |
| `daily` | Variáveis diárias (csv) | `temperature_2m_max,temperature_2m_min,precipitation_sum` |
| `timezone` | Fuso horário | `America/Recife` |
| `past_days` | Dias históricos | `7` |
| `forecast_days` | Dias forecast | `7` |
| `models` | Modelos (csv) | `ecmwf_ifs025,gfs_global` |

## Variáveis Disponíveis

### Horárias (`hourly`)
| Código | Variável | Unidade |
|--------|----------|---------|
| `temperature_2m` | Temperatura 2m | °C |
| `relative_humidity_2m` | Umidade relativa 2m | % |
| `precipitation` | Precipitação | mm |
| `rain` | Chuva | mm |
| `showers` | Pancadas | mm |
| `snowfall` | Neve | cm |
| `wind_speed_10m` | Vento 10m | km/h |
| `wind_direction_10m` | Direção vento 10m | ° |
| `wind_gusts_10m` | Rajadas 10m | km/h |
| `pressure_msl` | Pressão nível do mar | hPa |
| `surface_pressure` | Pressão superfície | hPa |
| `cloud_cover` | Nebulosidade | % |
| `visibility` | Visibilidade | m |
| `uv_index` | Índice UV | 0-11+ |
| `is_day` | Dia/noite | 0/1 |

### Diárias (`daily`)
| Código | Variável | Unidade |
|--------|----------|---------|
| `temperature_2m_max` | Temp. máxima | °C |
| `temperature_2m_min` | Temp. mínima | °C |
| `precipitation_sum` | Precip. total | mm |
| `rain_sum` | Chuva total | mm |
| `precipitation_hours` | Horas com precip. | h |
| `wind_speed_10m_max` | Vento máx. 10m | km/h |
| `wind_gusts_10m_max` | Rajada máx. 10m | km/h |
| `uv_index_max` | UV máx. | 0-11+ |
| `sunrise` | Nascer do sol | ISO 8601 |
| `sunset` | Pôr do sol | ISO 8601 |

## Cliente Python

```python
from src.api.open_meteo import OpenMeteo_Client

client = OpenMeteo_Client()

# Forecast + histórico 7 dias
df = client.get_forecast(
    latitude=-8.28,
    longitude=-35.03,
    hourly=[
        "temperature_2m", "precipitation",
        "wind_speed_10m", "relative_humidity_2m"
    ],
    daily=[
        "temperature_2m_max", "temperature_2m_min",
        "precipitation_sum", "uv_index_max"
    ],
    past_days=7,
    forecast_days=7,
    models=["ecmwf_ifs025", "gfs_global"],
)

# Retorna dict: {'hourly': DataFrame, 'daily': DataFrame, 'metadata': dict}
```

## Modelos Disponíveis

| Modelo | Resolução | Fonte | Uso Recomendado |
|--------|-----------|-------|-----------------|
| `ecmwf_ifs025` | 0.25° (~25km) | ECMWF | Melhor precisão global |
| `gfs_global` | 0.25° | NOAA | Backup, comparação |
| `icon_d2` | 2.2km | DWD | Alta resolução Europa |
| `jma_gsm` | 20km | JMA | Ásia/Pacífico |

## Cache

- **TTL Forecast**: 1 hora (dados mudam a cada run)
- **TTL Histórico**: 24 horas (dados fixos)
- **Key**: `(lat, lon, hourly, daily, past_days, forecast_days, models)`
- **Storage**: `@st.cache_data` + Parquet em `data/cache/open_meteo/`

## Rate Limiting

- **Max requests/min**: 1000 (política generosa)
- **Retry**: Exponencial
- **Timeout**: 30s

## Schema de Validação (Pandera)

```python
OpenMeteoHourlySchema = pa.DataFrameSchema({
    "timestamp": pa.Column(pa.DateTime, nullable=False),
    "temperature_2m": pa.Column(pa.Float64, nullable=True),
    "precipitation": pa.Column(pa.Float64, nullable=True, checks=pa.Check.ge(0)),
    "wind_speed_10m": pa.Column(pa.Float64, nullable=True, checks=pa.Check.ge(0)),
    "relative_humidity_2m": pa.Column(pa.Float64, nullable=True, checks=pa.Check.between(0, 100)),
}, index=pa.Index(pa.DateTime), strict=False)
```

## Uso no ASI

Integrado no **API Hub** → aba "Open-Meteo":

1. **Nowcasting Card** (topo): Próximas 24h — temp, precip, vento, UV
2. **Série Temporal 7d+7d**: Gráfico combinado histórico (sólido) + forecast (tracejado)
3. **Ensemble Comparison**: Múltiplos modelos sobrepostos (sombreamento = incerteza)
4. **Alertas**: Thresholds configuráveis (precip > 50mm/dia, vento > 60km/h, UV > 8)
5. **Correlação**: Precipitação forecast vs TWI (pontos críticos)

## Alertas Configuráveis

```python
ALERT_THRESHOLDS = {
    "precipitation_24h": 50.0,    # mm
    "wind_gust_max": 60.0,         # km/h
    "uv_index_max": 8,             # 0-11+
    "temperature_max": 35.0,       # °C
    "temperature_min": 15.0,       # °C
}
```

Exibidos como badges coloridos no header do painel.

## Vantagens vs NASA POWER

| Aspecto | Open-Meteo | NASA POWER |
|---------|------------|------------|
| Resolução temporal | Horária | Diária |
| Forecast | Sim (7d) | Não |
| Múltiplos modelos | Sim | Não (MERRA-2) |
| Latência | Near real-time | 2-3 meses |
| Histórico | 1940+ (archive) | 1980+ |
| API gratuita | Sim (1000/min) | Sim |