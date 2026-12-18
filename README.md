<div align="center">

<br/>

```
 █████╗ ███████╗██╗
██╔══██╗██╔════╝██║
███████║███████╗██║
██╔══██║╚════██║██║
██║  ██║███████║██║
╚═╝  ╚═╝╚══════╝╚═╝
```

# Atlas de Suscetibilidade a Inundações
### **SIGWeb — Geographic Information System for Flood Susceptibility Analysis**

<br/>

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.38%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![React](https://img.shields.io/badge/React-18-61DAFB?style=for-the-badge&logo=react&logoColor=white)
![Deck.gl](https://img.shields.io/badge/Deck.gl-8.9-00D4AA?style=for-the-badge&logo=deckdotgl&logoColor=white)
![MapLibre](https://img.shields.io/badge/MapLibre%20GL-4.7-007A33?style=for-the-badge&logo=maplibre&logoColor=white)
![DuckDB](https://img.shields.io/badge/DuckDB-1.1-FF6F61?style=for-the-badge&logo=duckdb&logoColor=white)
![Polars](https://img.shields.io/badge/Polars-1.10-4099D8?style=for-the-badge&logo=polars&logoColor=white)
![License](https://img.shields.io/badge/License-Apache%202.0-blue?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Stable%20v3.3.0-success?style=for-the-badge)
![Brazil](https://img.shields.io/badge/Made%20in-Brazil-009C3B?style=for-the-badge)

![CI](https://github.com/LuciolLima/ASI---Atlas-de-Suscetibilidade-a-Inundacoes/actions/workflows/ci.yml/badge.svg)
![Ruff](https://img.shields.io/badge/Ruff-Linting-FA5252?style=for-the-badge&logo=ruff&logoColor=white)
![MyPy](https://img.shields.io/badge/MyPy-Strict-9A67E7?style=for-the-badge&logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-59%20Passed-brightgreen?style=for-the-badge&logo=pytest&logoColor=white)
![Coverage](https://img.shields.io/badge/Coverage-%3E70%25-green?style=for-the-badge&logo=codecov&logoColor=white)

<br/>

> *"Translating terrain morphology into actionable flood risk intelligence."*

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Release History](#-release-history)
- [Objectives](#-objectives)
- [How It Works — The TWI Model](#-how-it-works--the-twi-model)
- [System Architecture](#-system-architecture)
- [Features](#-features)
- [Technology Stack](#-technology-stack)
- [Data Sourcing & Provenance](#-data-sourcing--provenance)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Legal & Licensing](#-legal--licensing)
- [Academic Credits & Acknowledgements](#-academic-credits--acknowledgements)

---

## 🌊 Overview

**ASI** (Atlas de Suscetibilidade a Inundações) is a **geospatial data engineering pipeline** wrapped in an interactive web-based Geographic Information System (SIGWeb). Developed to model, classify and visualize flood susceptibility across **Pernambuco state (185 municipalities)**, using physical-mathematical descriptors of terrain morphology (TWI) combined with multi-source meteorological, socio-economic and hydrological data.

At its core, the system translates raw topographic data — Digital Elevation Models (DEMs), slope measurements, and upstream contributing areas — into a structured susceptibility index, enriched with real-time meteorological data (Open-Meteo, NASA POWER), socio-economic vulnerability indicators (IPEA Atlas Brasil, IBGE SIDRA), and historical flood records. The entire platform renders through a fully interactive cartographic interface accessible directly from the browser.

**ASI v3.3.0** introduces a **Multi-Source Data Hub** with 5 integrated APIs, **Comparative Analytics** across 4 analysis modes, **ET0 Penman-Monteith** evapotranspiration modeling, and a complete **observability stack** (Prometheus, Grafana, Tempo, Loki, Pyroscope) with a custom **WebGL map engine** (React + Deck.gl + MapLibre) delivering 60fps rendering.

ASI is an **educational and scientific instrument**. It supports academic research, territorial planning studies, and spatial literacy development among students and researchers in geography, environmental engineering, and data science.

---

## 📅 Release History

| Version | Codename | Date | Key Deliverables |
|---------|----------|------|------------------|
| **v3.3.0** | **"Multi-Source Data Hub & Comparative Analytics"** | 17 Dez 2026 | 185 municípios × 5 APIs, IVS Composto IPEA, ET0 Penman-Monteith, IPEA Atlas Brasil, Comparativo Multi-Fonte (4 abas), Créditos/Atribuição UI+Docs |
| **v3.2.1** | **"Observability Stack & WebGL Map Engine"** | 10 Out 2026 | Full observability stack (7 components), AsiMap WebGL (60fps), DuckDB+Polars+GeoParquet, Cross-filter state machine, Design System, WCAG 2.1 AA |
| **v3.2.0** | **"Sprint 2 Complete"** | Set 2026 | 9/9 Sprint 2 items, SIPCB quality gates, 59 tests, CI/CD 6 jobs |
| **v3.1.0** | **"SIGWeb Core & TWI Engine"** | Ago 2026 | Streamlit + Folium, TWI classification, 185 municípios PE, Hydrography, Defesa Civil |
| **v3.0.0** | **"Initial Release"** | Jul 2026 | Cabo de Santo Agostinho focus, TWI model, ETL pipeline |

---

## 🎯 Objectives

The ASI project was conceived around six primary scientific and technical objectives:

**1. Spatial Modeling of Flood Susceptibility**
Apply the Topographic Wetness Index (TWI) as the primary physical descriptor to quantify the natural predisposition of terrain to hydrological accumulation, identifying areas of critical saturability across Pernambuco.

**2. Geospatial ETL Pipeline Design**
Build a robust, reproducible data engineering pipeline capable of ingesting raw geospatial attribute tables, reprojecting coordinate systems from UTM SIRGAS 2000 (EPSG:31985) to WGS84 (EPSG:4326), applying conditional risk classification, and loading processed datasets into interactive visualization engines (Folium + Deck.gl).

**3. Accessible Interactive Cartographic Interface**
Deliver fully browser-based GIS applications — both **Streamlit+Folium** (traditional) and **React+Deck.gl+MapLibre** (WebGL 60fps) — allowing exploration of susceptibility patterns without requiring desktop GIS software.

**4. Multi-layered Spatial Diagnostics**
Enable point-level diagnostics, buffer-based proximity analysis (500m radius), neighborhood risk clustering detection, and **multi-source comparative analytics** (TWI × Precipitation, Vulnerability × Hydrological Risk, Unified Time Series, Composite Alerts).

**5. Multi-Source Data Integration Hub**
Integrate 5 authoritative data sources (IBGE SIDRA, Open-Meteo, NASA POWER, IPEA Atlas Brasil, Local TWI) with consistent 185-municipality coverage, cache versioning, and robust merge validation.

**6. Academic Contribution to Territorial Planning**
Provide an empirical, reproducible basis for discussions on urban flood risk, land use planning, and infrastructure policy in coastal and semi-urban municipalities of Pernambuco.

---

## 🧮 How It Works — The TWI Model

The susceptibility model is grounded in the **Topographic Wetness Index (TWI)**, a geomorphometric descriptor developed from the seminal work of Beven & Kirkby (1979) in the TOPMODEL framework.

### The Core Equation

$$TWI = \ln\left(\frac{a}{\tan \beta}\right)$$

| Variable | Description |
|----------|-------------|
| **a** | Specific contributing area (m²/m) — the upslope area draining to a given point, divided by contour width. Represents the volume of water flux arriving at a location. |
| **tan β** | Local slope tangent — the gradient of the terrain surface. Represents the gravitational drainage potential. |

### Physical Interpretation

The relationship between these variables is inversely proportional to slope: **flat areas with large upstream catchments produce high TWI values**, indicating zones of natural water accumulation. Steep terrain with small contributing areas produces low TWI values, indicating zones of rapid drainage and low retention.

### Risk Classification Thresholds

| Class Code | TWI Range | Label | Hydrological Meaning |
|------------|-----------|-------|----------------------|
| `MUITO_BAIXO` | TWI < 4.0 | Very Low (Divide) | Ridgelines or high-gradient slopes. Flow accelerates without retention. |
| `BAIXO` | 4.0 – 8.0 | Low (Drainage) | Dissipation zones. Runoff without significant retention under normal conditions. |
| `MODERADO` | 8.0 – 12.0 | Moderate (Attention) | Hydrological transition. Ponding and localized flooding may occur during intense precipitation. |
| `ALTO` | 12.0 – 16.0 | High (Flooding Potential) | Strong hydraulic accumulation. Infiltration capacity is rapidly exceeded. |
| `CRITICO` | TWI ≥ 16.0 | Critical (Immediate Saturation) | Zones of extreme flow convergence. Near-certain saturation during any pluviometric event. |

---

## 🏗️ System Architecture

```mermaid
flowchart TB
    subgraph EXT["🌐 Fontes Externas"]
        GH_REL["GitHub Releases\n(data_V3.0-System.zip)"]
        APAC["APAC Pernambuco\n(Precipitação Histórica)"]
        IBGE["IBGE SIDRA API\n(População, Saneamento, Domicílios)"]
        NASA["NASA POWER API\n(MERRA-2 + ET0 Penman-Monteith)"]
        OM["Open-Meteo API\n(Nowcasting + Ensemble + Histórico)"]
        IPEA["IPEA Atlas Brasil\n(IDHM, Renda, Educação, Vulnerabilidade)"]
        INMET["INMET BDMEP\n(Validação ET0/Precipitação)"]
        CEMADEN["CEMADEN API\n(Alertas Geo-hidrológicos)"]
    end

    subgraph PIPE["⚙️ Pipeline de Dados (CI/CD + Qualidade)"]
        VAL["scripts/validate_data.py\n+ Pandera Schemas"]
        CHK["scripts/generate_checksum.py\n+ SHA256"]
        GH_ACTIONS[".github/workflows/ci.yml\n6 Jobs: lint, type, test, build, security, deploy"]
        QUAL["SIPCB: Ruff + MyPy Strict + Pandera + Pytest"]
    end

    subgraph CORE["🧠 Core Spatial Engine"]
        DUCKDB["DuckDB + Polars\nSub-ms Spatial Queries"]
        PARQUET["GeoParquet ZSTD\nCompressed Storage"]
        TWI_ENGINE["TWI Engine\nSlope + Contributing Area"]
        IVS_ENGINE["IVS Composto IPEA\n4 Dimensões Ponderadas"]
        ET0_ENGINE["ET0 Penman-Monteith FAO-56\nBalanço Hídrico + Excedente"]
    end

    subgraph API["🔌 API Hub (5 Fontes Unificadas)"]
        HUB["api_hub.py\nOrquestrador Unificado"]
        OM_CLI["OpenMeteoClient\nPrecip + Temp + Ensemble"]
        NP_CLI["NASAPOWERClient\nAgromet + ET0 + Balanço"]
        SIDRA_CLI["IBGESIDRAClient\nPop + Saneamento + IVS"]
        IPEA_CLI["IPEAAtlasClient\nIDHM + Renda + Educação"]
    end

    subgraph APP_ST["📱 Streamlit App (Legado + Novo)"]
        LOAD["data_loader.py\nCache Local + Fallback + DuckDB"]
        UI["components.py\nUX Core: Skeletons, Toasts, Theme"]
        MAP_FOLIUM["map_engine.py\nFolium + MarkerCluster + HeatMap"]
        MAP_WEBGL["AsiMap React\nDeck.gl + MapLibre 60fps"]
        ANAL["analytics.py\nGeoestatística + Correlações + IRA"]
        COMP["charts.py\nComparativo Multi-Fonte (4 Abas)"]
        REPORT["report_generator.py\nDiagnóstico Pontual + Buffer 500m"]
        CREDS["render_credits_panel()\nAtribuição Completa UI"]
    end

    subgraph OBS["📊 Observabilidade Stack"]
        PROM["Prometheus 2.47+\nMétricas + Alertas"]
        GRAF["Grafana 11.0+\nDashboards Provisionados"]
        TEMPO["Tempo 2.4+\nDistributed Tracing"]
        LOKI["Loki 2.9+\nLog Aggregation"]
        PYRO["Pyroscope 1.5+\nContinuous Profiling"]
        ALERT["Alertmanager 0.27+\nAlert Routing"]
        OTEL["OpenTelemetry 1.22+\nInstrumentação Unificada"]
    end

    subgraph OUT["📤 Saídas & Entregáveis"]
        MAP_OUT["Mapa Interativo\nFolium/Leaflet + WebGL"]
        DASH["Dashboards Plotly\n+ Tabelas Filtráveis"]
        COMP_OUT["Comparativo Multi-Fonte\n4 Abas Integradas"]
        CSV["Export CSV\n(Filtrado)"]
        PDF["Relatórios PDF\n(Planejado v3.4)"]
    end

    GH_REL -->|Download + Checksum| LOAD
    APAC -->|CSV Histórico| LOAD
    IBGE -->|API SIDRA| SIDRA_CLI
    NASA -->|API POWER| NP_CLI
    OM -->|API Open-Meteo| OM_CLI
    IPEA -->|Atlas Brasil| IPEA_CLI
    INMET -.->|Validação ET0| ET0_ENGINE
    CEMADEN -.->|Validação Alertas| COMP

    LOAD -->|DataFrame Validado| UI
    VAL -.->|Valida Schema| LOAD
    CHK -.->|Verifica Integridade| LOAD
    GH_ACTIONS -->|CI/CD| VAL
    GH_ACTIONS -->|CI/CD| CHK

    UI -->|Config + Filtros| MAP_FOLIUM
    UI -->|Config + Dados| ANAL
    UI -->|Click Ponto| REPORT
    UI -->|Toggle APIs| HUB
    UI -->|Comparativo| COMP
    UI -->|Créditos| CREDS

    HUB --> OM_CLI & NP_CLI & SIDRA_CLI & IPEA_CLI
    SIDRA_CLI -->|IVS Composto| IVS_ENGINE
    NP_CLI -->|ET0 + Balanço| ET0_ENGINE
    IPEA_CLI -->|IDHM + Vuln| IVS_ENGINE

    MAP_FOLIUM --> MAP_OUT
    MAP_WEBGL --> MAP_OUT
    ANAL --> DASH
    COMP --> COMP_OUT
    REPORT --> DASH
    UI --> CSV

    LOAD --> DUCKDB
    DUCKDB --> PARQUET
    TWI_ENGINE --> PARQUET
    IVS_ENGINE --> PARQUET
    ET0_ENGINE --> PARQUET

    classDef ext fill:#1a1a2e,stroke:#00b4d8,stroke-width:2px,color:#fff
    classDef pipe fill:#16213e,stroke:#e94560,stroke-width:2px,color:#fff
    classDef core fill:#0f3460,stroke:#4ecca3,stroke-width:2px,color:#fff
    classDef api fill:#1b2a4a,stroke:#ffd700,stroke-width:2px,color:#fff
    classDef app fill:#0f0f23,stroke:#2e86c1,stroke-width:2px,color:#fff
    classDef obs fill:#2d1b4e,stroke:#bb86fc,stroke-width:2px,color:#fff
    classDef out fill:#0d1b2a,stroke:#1e90ff,stroke-width:2px,color:#fff

    class GH_REL,APAC,IBGE,NASA,OM,IPEA,INMET,CEMADEN ext
    class VAL,CHK,GH_ACTIONS,QUAL pipe
    class DUCKDB,PARQUET,TWI_ENGINE,IVS_ENGINE,ET0_ENGINE core
    class HUB,OM_CLI,NP_CLI,SIDRA_CLI,IPEA_CLI api
    class LOAD,UI,MAP_FOLIUM,MAP_WEBGL,ANAL,COMP,REPORT,CREDS app
    class PROM,GRAF,TEMPO,LOKI,PYRO,ALERT,OTEL obs
    class MAP_OUT,DASH,COMP_OUT,CSV,PDF out
```

---

## 🏗️ Architecture Diagram (Excalidraw)

The interactive architecture diagram is available as [`architecture.excalidraw`](docs/architecture.excalidraw) — drag and drop onto [excalidraw.com](https://excalidraw.com) to view/edit.

---

## 🚀 Features

### 🗺️ Interactive Cartographic Rendering (Dual Engine)

| Engine | Technology | Performance | Use Case |
|--------|------------|-------------|----------|
| **Folium/Leaflet** | Python + JS | ~30fps | Traditional GIS, compatibility, PDF export |
| **AsiMap (WebGL)** | React + Deck.gl + MapLibre | **60fps sustained** | High-density points, smooth pan/zoom, 3D terrain |

**Capabilities (both engines):**
- **Three basemap styles:** Standard (OpenStreetMap), High Contrast Light (CartoDB Positron), Dark Mode (CartoDB Dark Matter)
- **Municipal boundary overlay** — all 185 PE municipalities (`pe_municipios_2024.json`) as transparent delimiters with hover tooltips
- **TWI point sample layer** with risk-coded color markers; **MarkerCluster mode** for performance optimization
- **Kernel Density Heatmap** for high-risk cluster visualization (Critical + High classes)
- **Hydrographic network layer** — rivers and streams from APAC/ANA (`Hidrografia_Pernambuco.geojson`)
- **Historical flood events layer** — SEPDEC occurrences by severity (LEVE / MODERADA / GRAVE) with popup and year range filter
- Native map scale bar and fullscreen control

### 🔍 Spatial Filters
- **Spatial unit filtering** (Recorte Espacial) by neighborhood/administrative boundary
- **TWI minimum threshold slider** (Limiar TWI Mínimo) for dynamic severity filtering
- **Year range filter** for historical flood events (Janela Temporal)
- Active filter display with sample count feedback

### 📍 Point-Level Diagnostics
- Click-to-inspect vector sample; diagnostic card header **dynamically colored** by the TWI class of the selected point
- Displays: TWI value, slope (°), altitude (m), land use (MapBiomas), IBGE urban classification, technical recommendation
- Optional **geomorphometric notation** (academic mode)
- **Nearby historical flood events** listed within buffer proximity

### 🔵 Buffer Proximity Analysis (500m Radius)
- Geodesic distance calculation (via GeoPy) for all neighboring points
- Critical/High risk point count within radius; dynamic alert escalation
- Donut chart of risk composition within buffer

### 📊 Statistical Dashboards
- **Análise Geoestatística** — proportional composition, TWI frequency distribution, spatial dispersion scatter, land use × susceptibility matrix
- **Série Histórica de Precipitação (INMET/APAC)** — time series by meteorological station with max, mean, median
- **Painel Defesa Civil PE 2024–2026** — human damages (deaths, displaced, homeless, injured) and material damages across 78 municipalities
- **Ranking IRA por Bairro** — Aggregated Risk Index with weighted TWI class scores (CRÍTICO=5 → MUITO_BAIXO=1) per neighborhood

### 🔬 **NEW v3.3 — Comparative Analytics Hub (4 Integrated Tabs)**

| Tab | Analysis | Sources | Output |
|-----|----------|---------|--------|
| **📊 TWI × Precipitação** | Scatter TWI vs Precip média 30d (amostra 15 municípios), correlação Pearson, linha de tendência, série temporal 30d | TWI local + Open-Meteo + NASA POWER | Identifica municípios com alto TWI + alta precip = risco composto |
| **🔴 Vuln. Social × Risco Hidrológico** | Matriz IVS vs Score Hidrológico (umidade solo + precip + TWI), 4 quadrantes (CRÍTICO/ALTO/MODERADO/BAIXO), priorização Top 20 | IVS Composto + NASA POWER + TWI | Priorização de recursos para defesa civil |
| **📈 Série Temporal Unificada** | Merge temporal Open-Meteo + NASA POWER por data, 4 subplots (Precip, Temp, Umidade Solo, Rad/Vento/Pressão), hover unificado | Open-Meteo + NASA POWER | Visão integrada de forçantes meteorológicos |
| **🚨 Alertas Compostos** | Regras multi-indicador (Precip > 30/50mm, Umidade > 80/90%, IVS Alto + Chuva, TWI Alto + Chuva), tabela alertas + resumo por município | Todas | Sistema de alerta antecipado baseado em evidência |

**Robustez:** Validação de colunas antes do merge (`validate='1:1'`), cache forçado (`_version="v2"` IVS, `"v1"` IPEA), error handling gracioso.

### 📥 Data Export
- Export the currently filtered TWI dataset as a semicolon-separated UTF-8 CSV (Export · CSV Filtrado)

### 🎨 Professional GIS UI/UX
- Full CSS redesign: **IBM Plex Mono** (labels, values, tabs) + **IBM Plex Sans** (body)
- Dark theme: `#080C10` background, steel blue `#2E86C1`, cyan `#00B4D8`
- Nested submenus within each control panel (`// CARTOGRAFIA`, `// FILTRAGEM VETORIAL`, `// MÓDULOS ANALÍTICOS`, `// HUB DE DADOS EXTERNOS`)
- Hover micro-interactions, smooth transitions, pulse animation on critical alerts
- **Design System v3.2.1:** Tokens (colors, spacing, typography, shadows, motion), Atomic Components (Button, Input, Card, Badge, Tooltip, Modal), Composite Components (DeckMapPanel, ChartContainer, FilterBar, Sidebar), Theme Provider (Dark/Light + High Contrast + Reduced Motion)

### ♿ Accessibility (WCAG 2.1 AA) — v3.2.1
- `prefers-reduced-motion` disables particles, parallax, entrance animations
- `prefers-contrast: more` activates high contrast mode
- `focus-visible` outlines on all interactive elements
- ARIA labels + semantic landmarks + skip links
- Minimum contrast 4.5:1 (AA) / 7:1 (AAA large text)

### 📜 **NEW v3.3 — Credits & Attribution System**
- **UI Runtime:** `render_credits_panel()` expander in sidebar/Hub with all providers categorized
- **Static Docs:** `docs/credits.md` with detailed licenses per provider
- Categories: Geoespaciais Oficiais, Socioeconômicos, Meteorológicos, Sensoriamento Remoto, Validação, Tecnologias Open Source, Licenças

### 📚 Technical Documentation Module (DTM)
- In-app **TWI mathematical formulation** with LaTeX rendering
- **ETL pipeline documentation** (Extract → Reproject → Classify → Load)
- **Official data sources** reference panel
- **Methodological disclaimer** and limitation notice
- Embeddable **Markdown academic documentation** (`DTM_doc.md`)

---

## 🛠️ Technology Stack

| Layer | Technology | Version | Role |
|-------|-----------|---------|------|
| **Web Framework (Legacy)** | Streamlit | ≥ 1.38.0 | Application server, UI components, session state |
| **Web Framework (Modern)** | React + TypeScript + Vite | 18 / 5.3 / 5 | WebGL map component (AsiMap) |
| **Cartographic Engine (Legacy)** | Folium + Leaflet.js | ≥ 0.16.0 | Interactive map rendering with Canvas optimization |
| **Cartographic Engine (Modern)** | Deck.gl + MapLibre GL | 8.9 / 4.7 | WebGL 60fps rendering, GPU-accelerated layers |
| **Streamlit-Folium Bridge** | streamlit-folium | ≥ 0.20.0 | Bidirectional communication between map and app |
| **Streamlit-React Bridge** | streamlit-components | 1.0 | PostMessage bridge for AsiMap ↔ Streamlit |
| **Coordinate Reprojection** | PyProj | ≥ 3.6.0 | CRS transformation (EPSG:31985 → EPSG:4326) |
| **Geodesic Computation** | GeoPy | ≥ 2.4.0 | Accurate ellipsoidal distance calculation (500m buffer) |
| **Spatial Engine** | DuckDB + Polars | 1.1 / 1.10 | Sub-millisecond spatial queries, GeoParquet ZSTD |
| **Data Processing** | Pandas | ≥ 2.2.0 | ETL pipeline, classification, filtering |
| **Statistical Visualization** | Plotly | ≥ 5.22.0 | Interactive charts (pie, histogram, scatter, bar) |
| **API Clients** | httpx + tenacity | ≥ 0.27 / 8.2 | Async HTTP with retry/backoff/circuit breaker |
| **Observability** | OpenTelemetry + Prometheus Client | 1.22 / 0.19 | Distributed tracing, metrics, profiling |
| **Quality Gates** | Ruff + MyPy + Pandera + Pytest | Latest | Lint, strict types, schema validation, testing |
| **Language** | Python | ≥ 3.11 | Core runtime (3.11.15 tested) |

---

## 📊 Data Sourcing & Provenance

All spatial and attribute datasets used in ASI were compiled from official Brazilian and international data infrastructure providers. All data has been processed and redistributed in accordance with the terms of use of each respective source.

---

### 🏛️ Brazilian Government & Institutional Sources

**Instituto Brasileiro de Geografia e Estatística (IBGE)**
- **SIDRA API** (`apisidra.ibge.gov.br`): Tabelas agregadas — população, saneamento, domicílios (variáveis D4-D9 limitadas na API legada)
- **Microdados Censo 2022** (FTP: `ftp.ibge.gov.br/Censos/Censo_Demografico_2022/`): Saneamento detalhado, rendimento, escolaridade — **planejado para v3.4**
- Malhas territoriais municipais 2024 (185 municípios PE)
- DEM/SRTM derivados para computação de TWI

**Prefeitura Municipal do Cabo de Santo Agostinho**
- Primary cartographic base, official neighborhood boundary shapefiles (`bairros_cabo_oficial.json`), urban zoning classifications

**SEINFRA-PE — Secretaria de Infraestrutura do Estado de Pernambuco**
- State-level infrastructure guidelines, road network data, macro-zoning territorial directives

**APAC — Agência Pernambucana de Águas e Clima**
- Watershed parameters, hydrographic basin boundaries, historical precipitation modeling data
- `Hidrografia_Pernambuco.geojson` (rede hidrográfica)

**CONDEPE-FIDEM — Agência Estadual de Planejamento e Pesquisas de Pernambuco**
- Regional planning studies and spatial macrozoning reports

**Defesa Civil PE / SEPDEC**
- Ocorrências consolidadas 2010-2023 (78 municípios, `defesacivil_pe_consolidado.csv`)
- Danos humanos e materiais por evento

---

### 📈 Socioeconomic & Vulnerability Sources

**IPEA — Instituto de Pesquisa Econômica Aplicada**
- **Atlas Brasil** (`https://www.ipea.gov.br/atlasbrasil/`): IDHM (global, renda, educação, longevidade), renda domiciliar per capita, anos de estudo, expectativa de vida, vulnerabilidade social, pobreza/extrema pobreza, Gini
- Dados baseados no Censo 2022 processados pelo IPEA
- **Licença:** Dados abertos — uso livre com atribuição

---

### 🌤️ Meteorological & Agrometeorological Sources

**NASA POWER** (`https://power.larc.nasa.gov/`)
- MERRA-2 reanalysis (1981-presente): precipitação, temperatura, umidade solo, radiação, vento, pressão
- **ET0 Penman-Monteith FAO-56** calculado localmente a partir de variáveis MERRA-2
- Balanço hídrico diário (P - ET0) e excedente hídrico acumulado
- **Licença:** Domínio público / Creative Commons

**Open-Meteo** (`https://open-meteo.com/`)
- Forecast 7d + histórico 7d + ensemble models (ECMWF, GFS, ICON, AROME)
- Precipitação, temperatura, umidade, vento, pressão, radiação, cobertura de nuvens
- **Licença:** CC-BY 4.0 (atribuição obrigatória)

**INMET — Instituto Nacional de Meteorologia** (`https://apitempo.inmet.gov.br/`)
- BDMEP: Estações automáticas e convencionais validadas
- Séries históricas de precipitação, temperatura, umidade, vento
- **Uso em ASI:** Calibração ET0 e validação de precipitação
- **Licença:** Dados públicos governamentais

**CEMADEN — Centro Nacional de Monitoramento e Alertas de Desastres Naturais** (`https://api.cemaden.gov.br/`)
- Rede 1.500+ estações pluviométricas em tempo real
- Alertas de risco geo-hidrológico
- **Uso em ASI:** Validação de alertas compostos e precipitação extrema
- **Licença:** Dados públicos governamentais

---

### 🛰️ Remote Sensing & Scientific Sources

**MapBiomas Project** — [mapbiomas.org](https://mapbiomas.org)
- Coleção 8: Land use/land cover 1985-2022 (30m)
- Classes: Floresta (3), Pastagem (15), Infraestrutura Urbana (24), Área Não Vegetada (25), Corpos d'Água (33), Silvicultura (9), Mosaico Agricultura/Pastagem (21)
- **Licença:** CC-BY 4.0

**SRTM — Shuttle Radar Topography Mission (NASA/USGS)**
- Global DEM 30m resolution, base para slope e contributing area
- Acessado via canais de distribuição IBGE
- **Licença:** Domínio público

**ESA / Copernicus**
- Sentinel-1 SAR: Extensão real de inundação (validação)
- Sentinel-2 Optical: Cobertura de solo
- WorldCover 10m: Land cover global
- **Licença:** Creative Commons / Domínio público

**JAXA / METI**
- ALOS AW3D30 DSM 30m
- **Licença:** Creative Commons

**CHIRPS / UCSB**
- Precipitação quasi-global 0.05°
- **Licença:** CC-BY 4.0

---

### 🎓 Academic Institution

**FACEP — Faculdade de Ciências Educacionais de Pernambuco**
- Institutional context and academic framework within which this project was developed
- Applied research in geospatial analysis and data science education

---

## 💿 Installation

> **Before proceeding**, read the full Terms of Use available in:
> - `ASI_Termos_de_Uso_PT.docx` (Portuguese)
> - `ASI_Terms_of_Use_EN.docx` (English)
>
> For detailed step-by-step installation instructions, refer to **`INSTRUCTIONS.md`**.

### Quick Start

**1. Clone the repository**
```bash
git clone https://github.com/LuciolLima/ASI---Atlas-de-Suscetibilidade-a-Inundacoes.git
cd ASI---Atlas-de-Suscetibilidade-a-Inundacoes
```

**2. Download the geospatial dataset**

The `data_V3.0` folder is not included in the repository due to file size constraints.
Download it from the official Google Drive link:

```
https://drive.google.com/file/d/1bmu7YR-gXdqL6Qstw1yMd0HpoqAZ_ik3/view?usp=sharing
```

Move the extracted `data_V3.0` folder to the project root (same level as `app.py`).

**3. Run the launcher**

```
Double-click: launch.bat
```

The launcher will automatically:
- Validate Python version (≥ 3.11 required)
- Verify and rename `data_V3.0` → `data`
- Validate the full project structure
- Install all dependencies from `requirements.txt`
- Launch the SIGWeb at `http://localhost:8501`

### System Requirements

| Requirement | Minimum | Recommended |
|-------------|---------|-------------|
| OS | Windows 10 (64-bit) or higher | Windows 11 |
| Python | 3.11+ | 3.11.15 |
| RAM | 4 GB | 8 GB |
| Disk Space | 500 MB free | 2 GB |
| Internet | Required on first run | Required for API calls |
| Browser | Chrome, Firefox or Edge (recent) | Chrome 120+ |
| GPU | Integrated | Dedicated (for WebGL 60fps) |

### Development Setup (Optional)

```bash
# Virtual environment
python -m venv .venv
.venv\Scripts\activate

# Dependencies
pip install -r requirements.txt

# Quality gates
ruff check src/
mypy --strict src/
pytest tests/ -v

# Observability stack (Docker)
docker-compose -f docker-compose.observability.yml up -d
docker-compose -f docker-compose.monitoring.yml up -d
```

---

## 🎮 Usage

Once the SIGWeb is running in your browser (`http://localhost:8501`):

1. **Select a basemap style** — open `// CARTOGRAFIA` → `TILESET BASE` (OSM · Topográfico / CartoDB · Positron / CartoDB · Dark Matter)
2. **Toggle map layers** — open `OVERLAY DE CAMADAS`: municipal mesh, TWI points, hydrographic network, historical flood events, heatmap
3. **Apply spatial filters** — open `// FILTRAGEM VETORIAL`: filter by neighborhood (`Recorte Espacial`) or minimum TWI (`Limiar TWI Mínimo`)
4. **Enable diagnostics** — activate `Inspeção · Ponto` and click any point on the map; the diagnostic card header color reflects the TWI class of the selected point
5. **Explore the buffer analysis** — view 500m risk distribution and nearby historical flood events around the selected point
6. **Open the statistical dashboards** — activate `Dashboard Geoestatístico` for TWI analysis, precipitation history (INMET/APAC), and Defesa Civil PE panel; activate `Ranking IRA · Por Bairro` for neighborhood risk ranking
7. **🆕 Explore Hub de Dados Externos** — nova seção com 5 abas:
   - **Open-Meteo**: Precipitação, temperatura, forecast 7d
   - **NASA POWER**: Agrometeorologia + **ET0 + Balanço Hídrico + Excedente**
   - **IBGE SIDRA**: População, saneamento, **IVS Composto IPEA**
   - **IPEA Atlas**: **IDHM, Renda, Educação, Vulnerabilidade, Pobreza, Gini**
   - **Comparativo**: **4 abas integradas** (TWI×Precip, IVS×Hidro, Série Temporal, Alertas)
8. **Export data** — use `Export · CSV Filtrado` to download the active filtered dataset
9. **🆕 View Credits** — open `📜 Créditos e Atribuições de Dados` no sidebar para ver todas as fontes
10. **Read the methodology** — scroll to the *Documentação Técnica e Metodológica (DTM)* section at the bottom

---

## 📁 Project Structure

```
ASI/
│   .gitignore
│   app.py                              # Main Streamlit application entry point
│   ASI_Termos_de_Uso_PT.docx           # Terms of Use (Portuguese)
│   ASI_Terms_of_Use_EN.docx            # Terms of Use (English)
│   Credits.txt                         # Quick credits reference
│   INSTRUCTIONS.md                     # Installation and usage guide
│   launch.bat                          # Windows unified launcher
│   LICENSE                             # Apache License 2.0
│   README.md                           # This file
│   RELEASE_NOTES_v3.2.1.md             # Release notes v3.2.1
│   RELEASE_NOTES_v3.3.0.md             # Release notes v3.3.0
│   requirements.txt                    # Python dependencies
│
├───data/                               # Geospatial dataset (renamed from data_V3.0)
│   ├───curated/
│   │   └───attribute_tables/           # Processed TWI attribute tables
│   │           data_table.txt          # Main dataset (semicolon-separated, UTM coords)
│   │           data_table.txt.xml
│   │           Data_Table.xls
│   │           schema.ini
│   │           └───info/
│   │                   arc.dir
│   │
│   ├───raw/
│   │   ├───apac_exports/               # Precipitation data
│   │   │       precipitacao_nordeste.csv
│   │   │       precipitacao_pernambuco.csv
│   │   │
│   │   ├───arcmap_exports/             # GeoJSON boundary files
│   │   │       bairros_cabo_oficial.json       # Cabo neighborhoods (WGS84)
│   │   │       br_uf_2024.json                 # Brazil state boundaries
│   │   │       Data_Table.xls
│   │   │       mdt_points_tables.txt
│   │   │       pe_municipios_2024.json         # 185 PE municipalities (active layer)
│   │   │
│   │   ├───events/                     # Historical event data
│   │   │       defesacivil_pe_consolidado.csv  # SEPDEC 2024–2026 (78 municipalities)
│   │   │       historico_inundacoes.csv        # Flood event registry
│   │   │
│   │   └───qgis_exports/              # Hydrographic network
│   │           Hidrografia_Pernambuco.geojson
│   │
│   └───curated/                        # v3.2+ Curated Parquet Datasets
│       ├───ivs_componentes_pe.parquet  # IVS Composto IPEA (185 municípios)
│       ├───twi_municipios_pe.parquet   # TWI Sintético por região (185 municípios)
│       ├───ipea_atlas_pe.parquet       # IPEA Atlas Brasil (auto-gerado, 185 municípios)
│       └───municipios_pe_base.parquet  # Base coordenadas 185 municípios
│
├───docs/                               # Academic and methodological documentation
│   ├───academic_context/
│   │       credits.md                  # Full credits & licenses (expanded v3.3)
│   │       DTM_doc.md
│   │       institutions.md
│   │       project_origin.md
│   │       timeline.md
│   ├───ethics_and_use/
│   ├───methodology/
│   ├───project_overview/
│   ├───roadmap/
│   └───architecture.excalidraw         # Interactive architecture diagram
│
├───monitoring/                         # Observability Stack Configs (v3.2.1)
│   ├───grafana/
│   │   ├───dashboards/                 # Provisioned dashboards
│   │   └───provisioning/
│   ├───prometheus/
│   │       prometheus.yml
│   ├───loki/
│   │       loki-config.yml
│   ├───tempo/
│   │       tempo-config.yml
│   ├───pyroscope/
│   │       pyroscope-config.yml
│   ├───alertmanager/
│   │       alertmanager.yml
│   ├───otel-collector/
│   │       otel-config.yml
│   ├───docker-compose.observability.yml
│   └───docker-compose.monitoring.yml
│
├───outputs/                            # Generated outputs
│   ├───charts/
│   ├───dashboards/
│   ├───maps/
│   └───reports/
│
├───references/
│       articles.md
│       links.md
│       technical_docs.md
│
├───scripts/                            # Utility & CI/CD Scripts
│       generate_checksum.py            # SHA256 checksums for data integrity
│       validate_data.py                # Pandera schema validation
│       build_labeled_dataset.py
│       generate_mou.py
│       generate_onepager.py
│       init-postgis.sql
│       k6_load_test.js
│       migrate_to_postgis.py
│       spatial_validation.py
│
├───src/                                # Application source code
│   ├───analysis/
│   │       analytics.py                # Statistical dashboards (TWI, precip, Defesa Civil, IRA)
│   ├───api/                            # 🆕 API Hub v3.3
│   │       __init__.py
│   │       base.py                     # APIClient, APIConfig, APIResponse, cache
│   │       schemas.py                  # Pandera schemas for validation
│   │       ibge_sidra.py               # IBGE SIDRA Client + IVS Composto
│   │       open_meteo.py               # Open-Meteo Client
│   │       nasa_power.py               # NASA POWER Client + ET0 Penman-Monteith
│   │       ipea_atlas.py               # 🆕 IPEA Atlas Brasil Client
│   │       charts.py                   # Plotting + Hub UI + Comparativo + Credits
│   │       municipios_pe_coordenadas.json
│   ├───core/                           # 🆕 Core Infrastructure v3.2.1
│   │       __init__.py
│   │       config.py                   # Global settings
│   │       error_boundary.py           # Error handling with context
│   │       logging.py                  # Structured logging (JSON + console)
│   │       metrics.py                  # Prometheus metrics
│   │       tracing.py                  # OpenTelemetry tracing
│   │       health.py                   # Health checks
│   │       state_machine.py            # SelectionState + EventOrigin + debounce
│   ├───dashboard/
│   ├───processing/
│   │       data_loader.py              # ETL pipeline + all dataset loaders + DuckDB
│   ├───scripts/
│   │       utilits.py                  # Shared utility functions
│   ├───sigweb/
│   │       components.py               # UI components, navigation, GIS theme CSS
│   │       config.py                   # Global constants, paths, color palette
│   │       documentation.py            # In-app DTM documentation renderer
│   │       map_engine.py               # Folium map builder (all layers)
│   │       report_generator.py         # Point-level diagnostic report generator
│   │       map/                        # 🆕 AsiMap WebGL Component (v3.2.1)
│   │       │   ├───src/
│   │       │   │   ├───components/     # React atomic components
│   │       │   │   ├───hooks/          # Custom hooks (useMap, useSelection)
│   │       │   │   ├───layers/         # Deck.gl layers (TWI, Heatmap, Clusters)
│   │       │   │   ├───theme/          # Design tokens + ThemeProvider
│   │       │   │   ├───utils/          # Helpers, formatters
│   │       │   │   ├───main.tsx        # Entry point + bridge init
│   │       │   │   └───App.tsx         # Main component
│   │       │   ├───asi_streamlit_template.html
│   │       │   ├───asi_folium_template.html
│   │       │   ├───package.json
│   │       │   ├───tsconfig.json
│   │       │   ├───vite.config.ts
│   │       │   └───index.html
│   │       └───streamlit_components/
│   │           └───asi_map/            # Streamlit component wrapper
│   └───streamlit_components/           # Legacy components
│
└───tests/                              # Test Suite
    ├───unit/
    │       test_state.py               # State machine tests (7 passing)
    └───integration/
```

---

## ⚖️ Legal & Licensing

This software is distributed under the **Apache License 2.0**, supplemented by additional contractual restrictions detailed in the official Terms of Use documents.

```
Copyright © ASI — Atlas de Suscetibilidade a Inundações
Licensed under the Apache License, Version 2.0

This software was developed entirely in Brazil and is governed
exclusively by the laws of the Federative Republic of Brazil,
regardless of the geographic location of the user or device.
```

**Key points:**
- ✅ Free to use for educational and research purposes
- ✅ Permitted to cite in academic work with proper attribution
- ❌ Prohibited to sell, sublicense or commercialize
- ❌ Prohibited to distribute modified versions without prior written authorization
- ❌ Prohibited to remove credits, copyright notices or authorship information

Full terms: [`ASI_Termos_de_Uso_PT.docx`](./ASI_Termos_de_Uso_PT.docx) · [`ASI_Terms_of_Use_EN.docx`](./ASI_Terms_of_Use_EN.docx)

---

## 📜 Third-Party Data Licenses

| Provider | Data | License | Attribution Required |
|----------|------|---------|---------------------|
| IBGE | DEM, Census, Boundaries, SIDRA | Public Domain / Open Data | Yes |
| IPEA | Atlas Brasil (IDHM, Vulnerability) | Open Data | Yes |
| NASA/USGS | SRTM, POWER MERRA-2 | Public Domain / CC | Yes |
| Open-Meteo | Weather Forecast/Historical | CC-BY 4.0 | **Yes (mandatory)** |
| INMET | BDMEP Stations | Public Data | Yes |
| CEMADEN | Real-time Stations | Public Data | Yes |
| MapBiomas | LULC Collection 8 | CC-BY 4.0 | Yes |
| ESA/Copernicus | Sentinel, WorldCover | CC / Public Domain | Yes |
| JAXA/METI | ALOS AW3D30 | CC | Yes |
| CHIRPS/UCSB | Precipitation | CC-BY 4.0 | Yes |

Full detailed credits: [`docs/credits.md`](docs/credits.md) or via UI: `📜 Créditos e Atribuições de Dados`

---

## 🎓 Academic Credits & Acknowledgements

This project would not exist without the intellectual guidance, institutional support and scientific rigor provided by the following individuals and organizations.

---

### 👨‍💻 Development

**Lúcio Luiz de Lima**
*Developer & Project Author*
Concept, architecture, data engineering pipeline, geospatial modeling, full-stack implementation of the ASI SIGWeb system (Streamlit + React WebGL), observability stack, API hub, comparative analytics.
🔗 [github.com/LuciolLima](https://github.com/LuciolLima) | ✉️ [Lucio0x01@proton.me](mailto:Lucio0x01@proton.me)

---

### 👨‍🏫 Academic Advisor & Scientific Supervisor

**Dr. Renilson Ramos**
*Researcher · Master in Geography and Geographic Analysis*
Scientific advisor and primary intellectual mentor throughout the development of this project. His expertise in geographic analysis, geomorphometry and spatial research methodology was instrumental in defining the theoretical framework, the selection of the TWI model, and the scientific validity of the susceptibility classification approach adopted by the ASI system. This project is a direct reflection of his guidance and commitment to applied geographic research.

---

### 👩‍🏫 Instructors & Educators

The following educators contributed to the academic formation that made this project possible:

| Instructor | Discipline | Contribution |
|------------|------------|--------------|
| **Prof.ª Bruna Kelly** | Biology | Ecological systems thinking and environmental contextualization of hydrological risk |
| **Prof.ª Gabrielly Simões** | Chemistry | Quantitative analysis methodology and scientific rigor in data interpretation |
| **Prof. Renilson Ramos** | Geography | Core geographic concepts, spatial analysis theory, territorial planning and flood dynamics |

---

### 🏛️ Institutional Support

**FACEPE — Fundação de Amparo à Ciência e Tecnologia de Pernambuco**  
**CNPq — Conselho Nacional de Desenvolvimento Científico e Tecnológico**  
Academic institution providing the educational and institutional framework within which the ASI project was developed and presented. Funded via Bolsa de Iniciação Científica e Tecnológica (BICT).

---

### 🌐 Data Providers

| Organization | Country | Contribution |
|-------------|---------|--------------|
| IBGE | 🇧🇷 Brazil | DEM, census data, administrative shapefiles, SIDRA API |
| Prefeitura Municipal do Cabo de Santo Agostinho | 🇧🇷 Brazil | Primary cartographic base, neighborhood boundaries |
| SEINFRA-PE | 🇧🇷 Brazil | State infrastructure and territorial directives |
| APAC | 🇧🇷 Brazil | Watershed parameters and precipitation modeling |
| CONDEPE-FIDEM | 🇧🇷 Brazil | Regional planning and macrozoning studies |
| IPEA | 🇧🇷 Brazil | Atlas Brasil: IDHM, renda, educação, vulnerabilidade, pobreza, Gini |
| NASA/USGS (SRTM) | 🌍 International | Global Digital Elevation Model |
| NASA POWER | 🌍 International | MERRA-2 reanalysis + ET0 modeling |
| Open-Meteo | 🌍 International | Forecast + historical + ensemble weather |
| INMET | 🇧🇷 Brazil | BDMEP validated stations (ET0 calibration) |
| CEMADEN | 🇧🇷 Brazil | Real-time pluviometric network (alert validation) |
| MapBiomas Project | 🌍 International | Land use/land cover classification |
| ESA/Copernicus | 🌍 International | Sentinel SAR/optical, WorldCover |
| JAXA/METI | 🌍 International | ALOS AW3D30 DSM |
| CHIRPS/UCSB | 🌍 International | Quasi-global precipitation |

---

<div align="center">

<br/>

---

*ASI — Atlas de Suscetibilidade a Inundações*  
*SIGWeb v3.3.0 · Stable Release "Multi-Source Data Hub & Comparative Analytics"*  
*Developed in Brazil · Governed by Brazilian Law · Apache License 2.0*

[![Repository](https://img.shields.io/badge/Repository-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/LuciolLima/ASI---Atlas-de-Suscetibilidade-a-Inundacoes)
[![Release v3.3.0](https://img.shields.io/badge/Release-v3.3.0-00D4AA?style=for-the-badge&logo=github)](https://github.com/LuciolLima/ASI---Atlas-de-Suscetibilidade-a-Inundacoes/releases/tag/v3.3.0)
[![Landing Page](https://img.shields.io/badge/Landing%20Page-Netlify-00C7B7?style=for-the-badge&logo=netlify)](https://asi-homepage.netlify.app/)
[![Streamlit App](https://img.shields.io/badge/Streamlit%20App-Cloud-FF4B4B?style=for-the-badge&logo=streamlit)](https://asi---atlas-de-suscetibilidade-a-inundacoes.streamlit.app/)

<br/><br/>

</div>