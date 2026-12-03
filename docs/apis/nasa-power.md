# NASA POWER API

Cliente para NASA POWER (Prediction of Worldwide Energy Resources) — dados agrometeorológicos globais.

## Endpoint Base

```
https://power.larc.nasa.gov/api/temporal/daily/point
```

## Parâmetros Principais

| Parâmetro | Descrição | Exemplo |
|-----------|-----------|---------|
| `parameters` | Variáveis (csv) | `T2M,PRECTOT,WS2M,RH2M` |
| `community` | Comunidade | `AG` (Agroclimatologia) |
| `latitude` | Latitude WGS84 | `-8.28` |
| `longitude` | Longitude WGS84 | `-35.03` |
| `start` | Data início (YYYYMMDD) | `20200101` |
| `end` | Data fim (YYYYMMDD) | `20240101` |
| `format` | Formato | `JSON` |

## Variáveis Disponíveis (AG Community)

| Código | Variável | Unidade | Descrição |
|--------|----------|---------|-----------|
| `T2M` | Temperatura 2m | °C | Média diária |
| `T2M_MAX` | Temp. máxima 2m | °C | Máxima diária |
| `T2M_MIN` | Temp. mínima 2m | °C | Mínima diária |
| `PRECTOT` | Precipitação | mm/dia | Total diário |
| `PRECTOTCORR` | Precip. corrigida | mm/dia | Com correção de viés |
| `WS2M` | Velocidade vento 2m | m/s | Média diária |
| `WS10M` | Velocidade vento 10m | m/s | Média diária |
| `RH2M` | Umidade relativa 2m | % | Média diária |
| `QV2M` | Umidade específica 2m | g/kg | Média diária |
| `PS` | Pressão superficial | kPa | Média diária |
| `ALLSKY_SFC_SW_DWN` | Radiação solar | MJ/m²/dia | Onda curta descendente |
| `CLRSKY_SFC_SW_DWN` | Rad. céu limpo | MJ/m²/dia | Onda curta descendente |

## Cliente Python

```python
from src.api.nasa_power import NASA_POWER_Client

client = NASA_POWER_Client()

# Série temporal para coordenada
df = client.get_point_timeseries(
    latitude=-8.28,
    longitude=-35.03,
    parameters=[
        "T2M", "T2M_MAX", "T2M_MIN",
        "PRECTOT", "WS2M", "RH2M"
    ],
    start_date="2020-01-01",
    end_date="2024-12-31",
)

# Retorna DataFrame com índice datetime, colunas = variáveis
```

## Cache

- **TTL**: 6 horas (dados históricos não mudam)
- **Key**: `(lat, lon, parameters, start, end)` arredondado para 0.01°
- **Storage**: `@st.cache_data` + Parquet em `data/cache/nasa_power/`

## Rate Limiting

- **Max requests/min**: 60 (política NASA)
- **Retry**: Exponencial + jitter
- **Timeout**: 60s (respostas podem ser grandes)

## Schema de Validação (Pandera)

```python
NASAPowerSchema = pa.DataFrameSchema({
    "timestamp": pa.Column(pa.DateTime, nullable=False),
    "T2M": pa.Column(pa.Float64, nullable=True, checks=pa.Check.greater_than_or_equal_to(-50)),
    "T2M_MAX": pa.Column(pa.Float64, nullable=True),
    "T2M_MIN": pa.Column(pa.Float64, nullable=True),
    "PRECTOT": pa.Column(pa.Float64, nullable=True, checks=pa.Check.greater_than_or_equal_to(0)),
    "WS2M": pa.Column(pa.Float64, nullable=True, checks=pa.Check.greater_than_or_equal_to(0)),
    "RH2M": pa.Column(pa.Float64, nullable=True, checks=pa.Check.between(0, 100)),
}, index=pa.Index(pa.DateTime), strict=False)
```

## Correção de Dados Faltantes

NASA POWER usa `-999` para missing values:

```python
# No cliente
df.replace(-999, np.nan, inplace=True)
df.interpolate(method='time', limit=3, inplace=True)  # Gap filling curto
```

## Uso no ASI

Integrado no **API Hub** → aba "NASA POWER":

1. Seleciona ponto no mapa (click) ou insere lat/lon
2. Escolhe variáveis (multi-select)
3. Define range temporal
4. Gera gráfico de série temporal (Plotly)
3. Opção de exportar CSV
4. Correlação com TWI (scatter T2M vs TWI, PRECTOT vs TWI)

## Limitações

- Resolução espacial: 0.5° × 0.5° (~50km) → suavização local
- Dados reanálise (MERRA-2), não observados in-situ
- Latência: ~2-3 meses para dados recentes
- Cobertura: global, mas qualidade varia por região