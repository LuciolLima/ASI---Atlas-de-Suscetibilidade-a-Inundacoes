# Fontes de Dados Científicas

## Modelos Digitais de Elevação (MDE)

### SRTM (Shuttle Radar Topography Mission)

| Parâmetro | Valor |
|-----------|-------|
| **Resolução** | 1 arc-second (~30m na equador) |
| **Versão** | SRTM v3 (void-filled) |
| **Provedor** | NASA/USGS/JPL |
| **Cobertura** | Global 60°N a 56°S |
| **Precisão vertical** | ~10m (RMSE global) |
| **Data aquisição** | Fevereiro 2000 (missão STS-99) |
| **Download** | `https://earthexplorer.usgs.gov` / `https://dwtkns.com/srtm30m/` |

**Uso no ASI**: Base para cálculo de declividade e área contribuinte (Flow Accumulation)

**Processamento**:
```bash
# Mosaico tiles SRTM para Cabo de Santo Agostinho
gdalwarp -t_srs EPSG:31985 -tr 30 30 -r bilinear \
  srtm_*_*.tif mde_cabo_utm31985.tif

# Preenchimento de voids (já void-filled v3)
# Cálculo Flow Direction (D8) → Flow Accumulation
```

### ALOS World 3D (AW3D30) - Alternativa

| Parâmetro | Valor |
|-----------|-------|
| **Resolução** | ~30m (1 arc-sec) |
| **Provedor** | JAXA/METI |
| **Precisão vertical** | ~5m (RMSE) - superior ao SRTM em áreas florestadas |
| **Licença** | Uso livre para pesquisa (registro JAXA) |

**Status**: Não usado atualmente (SRTM suficiente para escala macro)

### COP DEM (Copernicus DEM) - Alternativa

| Parâmetro | Valor |
|-----------|-------|
| **Resolução** | 30m (GLO-30) / 90m (GLO-90) |
| **Provedor** | ESA/Copernicus |
| **Precisão** | ~4-6m RMSE |
| **Licença** | CC-BY 4.0 / Open Data |

**Status**: Avaliação futura para substituição SRTM

## Cobertura e Uso do Solo

### MapBiomas Coleção 8 (2023)

| Parâmetro | Valor |
|-----------|-------|
| **Resolução** | 30m (Landsat) |
| **Período** | 1985-2022 (anual) |
| **Classes** | 27 classes (nível 1-3) |
| **Provedor** | MapBiomas (rede colaborativa) |
| **Download** | `https://mapbiomas.org/dados` |
| **Licença** | CC-BY 4.0 |

**Classes usadas no ASI (Código → Descrição)**:
| Código | Nível 1 | Nível 2 | Nível 3 |
|--------|---------|---------|---------|
| 3 | Floresta | Formação Florestal | - |
| 9 | Silvicultura | Silvicultura | - |
| 15 | Pastagem | Pastagem | - |
| 21 | Mosaico | Agropecuária | Mosaico Agricultura/Pastagem |
| 24 | Área Não Vegetada | Infraestrutura Urbana | - |
| 25 | Área Não Vegetada | Área Não Vegetada | - |
| 33 | Corpo Hídrico | Rio, Lago, Oceano | - |

**Uso no ASI**: Join espacial com pontos TWI → Matriz Uso do Solo × Risco

### ESA WorldCover 2021 - Alternativa

| Parâmetro | Valor |
|-----------|-------|
| **Resolução** | 10m (Sentinel-2) |
| **Classes** | 11 classes globais |
| **Provedor** | ESA |
| **Licença** | CC-BY 4.0 |

**Status**: Resolução superior, mas apenas 2021 (não série temporal)

## Dados Climáticos de Reanálise

### NASA POWER (Prediction of Worldwide Energy Resources)

| Parâmetro | Valor |
|-----------|-------|
| **Modelo** | MERRA-2 (Modern-Era Retrospective Analysis) |
| **Resolução espacial** | 0.5° × 0.5° (~50km) |
| **Resolução temporal** | Diária (1981-presente) |
| **Variáveis AG** | 20+ (T2M, PRECTOT, WS2M, RH2M, etc.) |
| **Provedor** | NASA Langley Research Center |
| **API** | `https://power.larc.nasa.gov/api/` |
| **Licença** | Domínio público (US Government Work) |

**Limitações**: Resolução grossa para escala municipal; suavização orográfica

### ERA5-Land (ECMWF) - Alternativa

| Parâmetro | Valor |
|-----------|-------|
| **Resolução** | 0.1° × 0.1° (~11km) |
| **Período** | 1950-presente |
| **Variáveis** | 50+ (solo, atmosfera, radiação) |
| **Provedor** | ECMWF / Copernicus Climate Data Store |
| **Licença** | CC-BY 4.0 |

**Status**: Superior ao NASA POWER; integração planejada (Sprint 4)

### CHIRPS (Climate Hazards Group) - Precipitação

| Parâmetro | Valor |
|-----------|-------|
| **Resolução** | 0.05° (~5km) |
| **Período** | 1981-presente |
| **Tipo** | Precipitação quasi-global |
| **Provedor** | UCSB / USGS |
| **Licença** | Domínio público |

**Uso**: Validação de precipitação extrema vs eventos históricos

## Dados de Validação

### Sentinel-1 SAR (Inundações Reais)

| Parâmetro | Valor |
|-----------|-------|
| **Sensor** | C-band SAR (VV+VH) |
| **Resolução** | 10m (IW mode) |
| **Revisit** | 6-12 dias (constelação A+B) |
| **Processamento** | SNAP / GEE / pyroSAR |
| **Produto** | Extensão de inundação (water mask) |
| **Licença** | Copernicus Open Data |

**Uso planejado**: Validação de eventos CRITICO/ALTO vs extensão real de inundação (Sprint 4)

### IBGE Censo 2022 - Setores Censitários

| Parâmetro | Valor |
|-----------|-------|
| **Resolução** | Setor censitário (~300 domicílios) |
| **Variáveis** | População, domicílios, saneamento, renda |
| **Geometria** | Polígonos (GeoJSON/Shapefile) |
| **Licença** | Domínio público / LAI |

**Uso planejado**: Índice de vulnerabilidade social × risco TWI (Sprint 4)

## Referências Metodológicas

1. **Farr et al. (2007)**. The Shuttle Radar Topography Mission. *Reviews of Geophysics*, 45(2), RG2004.

2. **Tadono et al. (2014)**. Generation of the 30m-resolution AW3D30. *Remote Sensing*, 6(9), 8528-8546.

3. **Gelaro et al. (2017)**. The Modern-Era Retrospective Analysis for Research and Applications, Version 2 (MERRA-2). *Journal of Climate*, 30(14), 5419-5454.

4. **Hersbach et al. (2020)**. The ERA5 global reanalysis. *Quarterly Journal of the Royal Meteorological Society*, 146(730), 1999-2049.

5. **Funk et al. (2015)**. The Climate Hazards Group InfraRed Precipitation with Stations (CHIRPS). *Scientific Data*, 2, 150066.

6. **Souza et al. (2020)**. MapBiomas Collection 5: Brazilian annual land cover maps. *Remote Sensing*, 12(17), 2843.

7. **Zanaga et al. (2021)**. ESA WorldCover 10m 2020. *ESA Living Planet Symposium*.

8. **Bamler & Hartl (1998)**. Synthetic aperture radar interferometry. *Inverse Problems*, 14(4), R1-R54.