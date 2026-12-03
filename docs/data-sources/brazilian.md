# Fontes de Dados Brasileiras

## Dados Geoespaciais Oficiais

### IBGE (Instituto Brasileiro de Geografia e Estatística)

| Dataset | Código/Link | Descrição | Uso no ASI |
|---------|-------------|-----------|------------|
| Malha Municipal 2024 | `pe_municipios_2024.json` | Limites dos 185 municípios PE | Contexto regional, join IBGE SIDRA |
| Grade Estatística | Censo 2022 | Setores censitários | Não usado (escala fina) |
| SIDRA API | `apisidra.ibge.gov.br` | Tabelas agregadas (saneamento, pop.) | API Hub → variáveis municipais |

**Licença**: Uso livre com citação (Lei 12.527/2011 - LAI)

### CPRM (Serviço Geológico do Brasil)

| Dataset | Fonte | Descrição | Uso no ASI |
|---------|-------|-----------|------------|
| WFS Geologia | `geoservicos.cprm.gov.br` | Geologia 1:1.000.000 | Não usado (planejado) |
| Mapa Geomorfológico | PDF/Shapefile | Unidades de relevo | Não usado |

**Licença**: Domínio público (Dados Abertos CPRM)

### ANA (Agência Nacional de Águas)

| Dataset | Fonte | Descrição | Uso no ASI |
|---------|-------|-----------|------------|
| Hidroweb | `hidroweb.ana.gov.br` | Séries fluviométricas/pluviométricas | Não usado (planejado) |
| Bacias Hidrográficas | Shapefile | Limites de bacias | Não usado |

**Licença**: Acesso livre (Lei 9.984/2000)

## Dados Estaduais (Pernambuco)

### APAC (Agência Pernambucana de Águas e Clima)

| Dataset | Formato | Período | Uso no ASI |
|---------|---------|---------|------------|
| Precipitação histórica | CSV | 1990-2024 | Validação cruzada TWI × chuva |
| Estações pluviométricas | CSV/GeoJSON | Ativas/inativas | Contexto de monitoramento |

**Acesso**: Solicitação formal + termo de uso | **Licença**: Uso não comercial

### SEINFRA-PE (Secretaria de Infraestrutura)

| Dataset | Formato | Descrição | Uso no ASI |
|---------|---------|-----------|------------|
| Hidrografia PE | GeoJSON | Rios, canais, açudes | Camada mapa (hidrografia) |
| Malha viária | Shapefile | Rodovias estaduais | Não usado |

**Acesso**: Portal SEINFRA dados abertos | **Licença**: CC-BY 4.0

### CONDEPE-FIDEM (Agência Estadual de Planejamento)

| Dataset | Formato | Descrição | Uso no ASI |
|---------|---------|-----------|------------|
| Zoneamento Cabo | Shapefile/GeoJSON | Zoneamento urbano | Não usado (planejado) |
| PDDU Cabo | PDF | Plano Diretor | Referência metodológica |

**Acesso**: Site CONDEPE-FIDEM | **Licença**: Uso livre com citação

### Prefeitura do Cabo de Santo Agostinho

| Dataset | Formato | Descrição | Uso no ASI |
|---------|---------|-----------|------------|
| Bairros oficiais | GeoJSON | 48 bairros (limites legais) | Filtro espacial, recorte |
| Imóveis/ITBI | CSV/Shapefile | Cadastro imobiliário | Não usado |

**Acesso**: Solicitação via SEPLAG/Secretaria de Planejamento | **Licença**: Uso interno pesquisa

## Dados de Eventos Históricos

### Defesa Civil de Pernambuco

| Dataset | Formato | Período | Variáveis |
|---------|---------|---------|-----------|
| Consolidado PE | CSV | 2010-2023 | municipio, lat, lon, severidade, dm_*, dh_* |

**Acesso**: Portal Defesa Civil PE / Solicitação LAI | **Licença**: Dados públicos (Lei 12.527/2011)

### Históricos Qualitativos

| Dataset | Origem | Descrição |
|---------|--------|-----------|
| `historico_inundacoes.csv` | Jornais, relatórios técnicos, memoriais | Eventos georreferenciados com descrição |

**Nota**: Curadoria manual, não exaustiva, viés de noticiabilidade

## Licenciamento Consolidado

| Categoria | Licença | Atribuição Obrigatória |
|-----------|---------|------------------------|
| IBGE | Domínio público / LAI | "Fonte: IBGE" |
| CPRM | Domínio público | "Fonte: CPRM" |
| ANA | Acesso livre | "Fonte: ANA" |
| APAC | Uso não comercial | "Fonte: APAC" + termo |
| SEINFRA-PE | CC-BY 4.0 | "Fonte: SEINFRA-PE" |
| CONDEPE-FIDEM | Uso livre | "Fonte: CONDEPE-FIDEM" |
| Prefeitura Cabo | Uso interno pesquisa | "Fonte: Prefeitura do Cabo" |
| Defesa Civil PE | Domínio público / LAI | "Fonte: Defesa Civil PE" |
| MapBiomas | CC-BY 4.0 | "Fonte: MapBiomas" |
| NASA POWER | Domínio público (US Gov) | "Fonte: NASA POWER" |
| Open-Meteo | CC-BY 4.0 | "Fonte: Open-Meteo" |
| SRTM (MDE) | Domínio público (USGS/NASA) | "Fonte: SRTM/NASA" |

## Rastreabilidade (Data Lineage)

Cada dataset em `data/curated/*.parquet` inclui metadados:

```python
# Exemplo: twi_points.parquet metadata
{
    "source_files": [
        "data/raw/arcmap_exports/Data_Table.xls",
        "data/raw/arcmap_exports/mdt_points_tables.txt"
    ],
    "transform_script": "scripts/convert_to_parquet.py",
    "transform_date": "2024-01-15T14:30:00Z",
    "crs_origem": "EPSG:31985 (SIRGAS 2000 UTM 25S)",
    "crs_destino": "EPSG:4326 (WGS84)",
    "validation_schema": "TwiTableSchema (Pandera)",
    "checksum_sha256": "a1b2c3d4e5f6...",
    "row_count": 12847,
    "column_count": 15
}
```

Armazenado como metadata Parquet (`df.attrs`) e em `data/checksums.json`.