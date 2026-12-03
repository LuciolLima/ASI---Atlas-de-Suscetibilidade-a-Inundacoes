# ASI — Atlas de Suscetibilidade a Inundações

<div class="asi-banner">
<h4>🗺️ SIGWeb para Análise de Suscetibilidade a Inundações</h4>
<p>Sistema de Informação Geográfica Web para modelagem, classificação e visualização de suscetibilidade a inundações no município de <strong>Cabo de Santo Agostinho, Pernambuco, Brasil</strong>, utilizando o <strong>Topographic Wetness Index (TWI)</strong> como descritor físico-matemático principal.</p>
</div>

<div class="asi-metric-grid">
<div class="asi-metric-card">
<div class="value">v3.1</div>
<div class="label">Versão Atual</div>
</div>
<div class="asi-metric-card">
<div class="value">Python 3.12+</div>
<div class="label">Runtime</div>
</div>
<div class="asi-metric-card">
<div class="value">Streamlit + Deck.gl</div>
<div class="label">Stack Principal</div>
</div>
<div class="asi-metric-card">
<div class="value">Apache 2.0</div>
<div class="label">Licença</div>
</div>
</div>

---

## 🎯 Objetivo Principal

O ASI traduz dados topográficos brutos — Modelos Digitais de Elevação (MDE), medidas de declividade e áreas de contribuição de fluxo upstream — em um **índice de suscetibilidade estruturado**, renderizado através de uma interface cartográfica totalmente interativa acessível diretamente do navegador.

> **Não é um sistema operacional de emergência.** É um instrumento educacional e científico para apoiar pesquisa acadêmica, estudos de planejamento territorial e desenvolvimento de alfabetização espacial.

## ⚡ Início Rápido

```bash
# 1. Clone o repositório
git clone https://github.com/LuciolLima/ASI---Atlas-de-Suscetibilidade-a-Inundacoes.git
cd ASI---Atlas-de-Suscetibilidade-a-Inundacoes

# 2. Execute o launcher (Windows)
launch.bat

# 3. Acesse no navegador
# http://localhost:8501
```

!!! info "Dados Geoespaciais"
    O dataset `data_V3.0` é baixado automaticamente do GitHub Releases na primeira execução (~200 MB). Requer conexão com internet no primeiro run.

## 🏗️ Arquitetura em Camadas

```mermaid
flowchart TB
    subgraph EXT["Fontes Externas"]
        GH[GitHub Releases<br/>data_V3.0-System.zip]
        APAC[APAC Pernambuco<br/>Precipitação]
        IBGE[IBGE SIDRA<br/>Demografia]
        NASA[NASA POWER<br/>Agrometeorologia]
        OM[Open-Meteo<br/>Nowcasting]
    end

    subgraph PIPE["Pipeline de Dados"]
        VAL[validate_data.py + Pandera]
        CHK[verify_checksums.py + SHA256]
        CI[GitHub Actions CI/CD]
    end

    subgraph APP["ASI App (Streamlit)"]
        LOAD[data_loader.py + Cache]
        UI[components.py + Design System]
        MAP[map_engine.py + Folium/Deck.gl]
        ANAL[analytics.py + Geoestatística]
        REPORT[report_generator.py]
        HUB[api_hub.py]
    end

    GH -->|Download + Checksum| LOAD
    APAC -->|CSV| LOAD
    IBGE -->|API| HUB
    NASA -->|API| HUB
    OM -->|API| HUB

    LOAD -->|DataFrame Validado| UI
    UI -->|Config + Filtros| MAP
    UI -->|Config + Dados| ANAL
    UI -->|Click Ponto| REPORT
    UI -->|Toggle APIs| HUB
```

## ✨ Funcionalidades Principais

| Categoria | Funcionalidades |
|-----------|-----------------|
| **Cartografia** | 4 basemaps (OSM, CartoDB Light/Dark/Voyager), malha municipal (185 municípios PE), hidrografia, heatmap de risco |
| **Filtros Espaciais** | Recorte por bairro, limiar TWI mínimo, janela temporal eventos históricos |
| **Diagnóstico Pontual** | Click-to-inspect com card colorido por classe TWI, buffer 500m (geodésico), gráfico de rosca de risco |
| **Dashboards** | Composição proporcional, frequência TWI, matriz uso do solo × risco, ranking IRA por bairro, correlação TWI × Defesa Civil |
| **APIs Externas** | IBGE SIDRA (censo/saneamento), NASA POWER (agrometeorologia 15+ parâmetros), Open-Meteo (nowcasting 7d histórico + 7d forecast) |
| **Exportação** | CSV filtrado (separador `;`, decimal `,`, UTF-8) |
| **Documentação In-App** | Formulação matemática TWI (LaTeX), pipeline ETL, fontes oficiais, disclaimer metodológico |

## 🛠️ Stack Tecnológico

| Camada | Tecnologia | Versão | Papel |
|--------|------------|--------|-------|
| Web Framework | Streamlit | ≥ 1.35.0 | Servidor app, componentes UI, session state |
| Cartografia | Folium + Leaflet.js | ≥ 0.16.0 | Mapa interativo com otimização Canvas |
| WebGL Map | Deck.gl + MapLibre | React 18 + Vite | 60fps, camadas Hexagon/Heatmap/Scatterplot |
| Reprojeção | PyProj | ≥ 3.6.0 | CRS EPSG:31985 → EPSG:4326 |
| Geodésia | GeoPy | ≥ 2.4.0 | Distância elipsoidal (buffer 500m) |
| Dados | Pandas + Polars + DuckDB | ≥ 2.2.0 | ETL, classificação, queries espaciais sub-ms |
| Visualização | Plotly | ≥ 5.22.0 | Gráficos interativos (pie, hist, scatter, bar) |
| Qualidade | Ruff + MyPy + Pandera + Pytest | Strict | Lint, types, schemas, 7 testes unitários |
| Observabilidade | Prometheus + Grafana + Tempo + Loki + Pyroscope | Docker Compose | Métricas, logs, traces, profiling |

## 📚 Navegação da Documentação

=== "Visão Geral"
    - [Objetivos](overview/objectives.md)
    - [Modelo TWI](overview/twi-model.md)
    - [Arquitetura](overview/architecture.md)

=== "Instalação"
    - [Requisitos](installation/requirements.md)
    - [Quick Start](installation/quickstart.md)
    - [Launcher Windows](installation/launcher.md)

=== "Uso"
    - [Interface](usage/interface.md)
    - [Mapa Interativo](usage/map.md)
    - [Filtros Espaciais](usage/filters.md)
    - [Diagnóstico de Ponto](usage/point-diagnostics.md)
    - [Dashboards](usage/dashboards.md)
    - [Exportação](usage/export.md)

=== "APIs Externas"
    - [IBGE SIDRA](apis/ibge-sidra.md)
    - [NASA POWER](apis/nasa-power.md)
    - [Open-Meteo](apis/open-meteo.md)

=== "Metodologia"
    - [Fundamentação Teórica](methodology/theory.md)
    - [Pipeline ETL](methodology/etl.md)
    - [Classificação de Risco](methodology/risk-classification.md)
    - [Correlação Cruzada](methodology/cross-correlation.md)

=== "Qualidade"
    - [Quality Gates](quality/gates.md)
    - [Lint (Ruff)](quality/lint.md)
    - [Types (MyPy)](quality/types.md)
    - [Testes](quality/tests.md)
    - [CI/CD](quality/ci-cd.md)

---

## 📄 Legal & Governança

- **Licença:** Apache 2.0 + Termos de Uso customizados
- **Lei aplicável:** Lei brasileira (independentemente da localização do usuário)
- **Foro:** Comarca de Recife/PE
- **Termos completos:** [PT](legal/terms-pt.md) · [EN](legal/terms-en.md)

## 🎓 Créditos Acadêmicos

**Desenvolvedor & Autor:** Lúcio Lima — Conceito, arquitetura, pipeline de dados, modelagem geoespacial, implementação full-stack

**Orientador Científico:** Dr. Renilson Ramos — Pesquisador, Mestre em Geografia e Análise Geográfica. Mentor intelectual principal, definiu framework teórico, seleção do modelo TWI e validade científica da classificação de suscetibilidade.

**Instituição:** FACEP — Faculdade de Ciências Educacionais de Pernambuco

**Provedores de Dados:** IBGE, Prefeitura do Cabo de Santo Agostinho, SEINFRA-PE, APAC, CONDEPE-FIDEM, MapBiomas, NASA/USGS (SRTM)

---

<div align="center">
<br/>
<em>ASI — Atlas de Suscetibilidade a Inundações</em><br/>
<em>SIGWeb v3.1 · Stable Release</em><br/>
<em>Desenvolvido no Brasil · Regido pela Lei Brasileira · Apache License 2.0</em>
</div>
