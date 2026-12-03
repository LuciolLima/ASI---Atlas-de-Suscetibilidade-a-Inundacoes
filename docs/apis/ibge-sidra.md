# IBGE SIDRA API

Cliente para API SIDRA do IBGE (versão legada `apisidra.ibge.gov.br`).

## Endpoint Base

```
https://apisidra.ibge.gov.br/values
```

## Parâmetros Principais

| Parâmetro | Descrição | Exemplo |
|-----------|-----------|---------|
| `t` | Código da tabela | `6579` (Saneamento) |
| `v` | Variáveis (csv) | `93,6574` |
| `n1` | Nível geográfico 1 | `all` (Brasil) |
| `n6` | Nível geográfico 6 | `2604102` (Cabo de Santo Agostinho) |
| `c` | Classificações | `11255[all]` |
| `f` | Formato | `j` (JSON) |

## Tabelas Utilizadas

| Tabela | Código | Descrição | Variáveis |
|--------|--------|-----------|-----------|
| Saneamento | 6579 | % domicílios com esgoto, água, lixo | 93, 6574, 6575 |
| População | 1301 | População residente | 93 |
| Domicílios | 6579 | Domicílios particulares permanentes | 93 |

## Cliente Python

```python
from src.api.ibge_sidra import IBGE_SIDRA_Client

client = IBGE_SIDRA_Client()

# Saneamento por município
df_saneamento = client.get_table(
    table_code="6579",
    variables=["93", "6574", "6575"],
    geo_level="n6",
    geo_filter="2604102",  # Cabo de Santo Agostinho
    classifications={"11255": "all"}
)

# Retorna DataFrame validado por schema Pandera
```

## Cache

- **TTL**: 24 horas (configurável)
- **Key**: `(table_code, variables, geo_level, geo_filter, classifications)`
- **Storage**: `@st.cache_data` + arquivo Parquet em `data/cache/ibge/`

## Rate Limiting

- **Max requests/min**: 30 (respeito ao servidor IBGE)
- **Retry**: Exponencial (1s, 2s, 4s, max 3 tentativas)
- **Timeout**: 30s

## Schema de Validação (Pandera)

```python
IBGESidraSchema = pa.DataFrameSchema({
    "municipio_cod": pa.Column(pa.Int64, nullable=False),
    "municipio_nome": pa.Column(pa.String, nullable=False),
    "variavel": pa.Column(pa.String, nullable=False),
    "valor": pa.Column(pa.Float64, nullable=True),
    "unidade": pa.Column(pa.String, nullable=False),
    "ano": pa.Column(pa.Int64, nullable=False),
}, strict=True)
```

## Tratamento de Erros

| Erro | Ação |
|------|------|
| 404 Tabela inexistente | Log warning, retorna DataFrame vazio |
| 500/503 Servidor indisponível | Retry exponencial, fallback cache |
| Schema inválido | Log error, retorna raw + warning UI |
| Timeout | Retry, depois fallback cache |

## Uso no ASI

Integrado no **API Hub** (sidebar → APIs Externas):

1. Seleciona tabela
2. Configura parâmetros
3. Preview de 10 linhas
4. Join espacial com `twi_points` (por `municipio_cod`)
5. Visualização no mapa (choropleth por variável)

## Limitações Conhecidas

- API v3 (`sidra.ibge.gov.br`) retorna 503 consistentemente → usa legado
- Cobertura: apenas municípios com dados disponíveis na tabela
- Atualização: depende do calendário IBGE (geralmente anual)