# Créditos Acadêmicos

## Desenvolvedor e Autor

**Lúcio Lima**
- Conceito, arquitetura, pipeline de dados, modelagem geoespacial, implementação full-stack
- Desenvolvimento: 2023-2024
- Contato: lucio.lima@facep.br
- GitHub: [@LuciolLima](https://github.com/LuciolLima)
- LinkedIn: [luciollima](https://linkedin.com/in/luciollima)

## Orientador Científico

**Dr. Renilson Ramos**
- Pesquisador, Mestre em Geografia e Análise Geográfica
- Mentor intelectual principal
- Definiu framework teórico, seleção do modelo TWI e validade científica da classificação de suscetibilidade
- Instituição: FACEP — Faculdade de Ciências Educacionais de Pernambuco
- Contato: renilson.ramos@facep.br

## Instituição

**FACEP — Faculdade de Ciências Educacionais de Pernambuco**
- Programa de Pós-Graduação em Geografia / Análise Geoespacial
- Apoio institucional à pesquisa e desenvolvimento
- Site: https://www.facep.br/

## Provedores de Dados

### Dados Geoespaciais Oficiais
- **IBGE** — Instituto Brasileiro de Geografia e Estatística
  - Malhas territoriais municipais (2024)
  - API SIDRA (tabelas agregadas: saneamento, população, domicílios)
  - Censo Demográfico 2022

- **CPRM** — Serviço Geológico do Brasil
  - Geologia, recursos minerais, risco geológico
  - WFS e dados abertos

- **ANA** — Agência Nacional de Águas e Saneamento Básico
  - Hidrologia, bacias hidrográficas, outorgas
  - Hidroweb (séries fluviométricas/pluviométricas)

- **APAC** — Agência Pernambucana de Águas e Clima
  - Precipitação histórica (1990-2024)
  - Estações pluviométricas
  - Alertas hidrológicos

- **SEINFRA-PE** — Secretaria de Infraestrutura e Recursos Hídricos de Pernambuco
  - Hidrografia estadual (rios, canais, açudes)
  - Obras hídricas e drenagem

- **CONDEPE-FIDEM** — Agência Estadual de Planejamento e Pesquisas
  - Planejamento territorial, zoneamento
  - PDDU do Cabo de Santo Agostinho

- **Defesa Civil de Pernambuco**
  - Histórico de ocorrências (2010-2023)
  - Danos materiais e humanos
  - Alertas e gestão de riscos

- **Prefeitura Municipal do Cabo de Santo Agostinho**
  - Limites oficiais dos 48 bairros
  - Zoneamento urbano, PDDU
  - Cadastro imobiliário

### Dados Científicos Globais
- **NASA / USGS** — SRTM (Shuttle Radar Topography Mission) 30m DEM
- **NASA POWER** — MERRA-2 reanalysis (agrometeorologia diária 1981-presente)
- **Open-Meteo** — Forecast 7d + histórico 7d + ensemble models (ECMWF, GFS, ICON)
- **MapBiomas** — Coleção 8 (cobertura/uso solo Brasil 1985-2022, 30m)
- **ESA / Copernicus** — Sentinel-1 SAR, Sentinel-2 optical, WorldCover 10m
- **JAXA / METI** — ALOS AW3D30 DSM 30m
- **CHIRPS / UCSB** — Precipitação quasi-global 0.05°

### Dados Socioeconômicos e Vulnerabilidade
- **IPEA** — Instituto de Pesquisa Econômica Aplicada
  - **Atlas Brasil** — Índices de desenvolvimento humano municipal (IDHM), vulnerabilidade social, renda, educação, longevidade
  - Dados do Censo 2022 processados: renda domiciliar per capita, anos de estudo, população vulnerável
  - API: https://www.ipea.gov.br/atlasbrasil/
  - Licença: Dados abertos — uso livre com atribuição
- **IBGE** — Microdados do Censo Demográfico 2022
  - Domícilios: saneamento, água, esgoto, lixo (variáveis D4-D9)
  - Responsáveis: rendimento, escolaridade, cor/raça
  - Disponíveis via FTP: ftp.ibge.gov.br/Censos/Censo_Demografico_2022/
  - Licença: Dados públicos — uso livre com atribuição

### Dados de Validação Hidrológica
- **INMET** — Instituto Nacional de Meteorologia
  - Estações automáticas e convencionais (precipitação, temperatura, umidade, vento)
  - BDMEP (Banco de Dados Meteorológicos) — séries históricas validadas
  - API: https://apitempo.inmet.gov.br/
  - Usado para calibração ET0 (Penman-Monteith) e validação precipitação
- **CEMADEN** — Centro Nacional de Monitoramento e Alertas de Desastres Naturais
  - Estações pluviométricas em tempo real (rede 1.500+ estações)
  - Alertas de risco geo-hidrológico
  - API: https://api.cemaden.gov.br/
  - Usado para validação alertas compostos e precipitação extrema
- **Sentinel-1 SAR** (ESA/Copernicus) — Extensão real de inundação
- **IBGE Censo 2022** — Setores censitários, vulnerabilidade social
- **Defesa Civil PE** — Ocorrências consolidadas (2010-2023)

## Tecnologias e Bibliotecas Open Source

### Core Python
- **Python 3.12+** — Linguagem principal
- **Streamlit 1.35+** — Framework web app
- **Pandas 2.2+** / **Polars** — DataFrames
- **DuckDB** — OLAP com extensão spatial
- **PyProj 3.6+** — Reprojeção coordenadas (EPSG:31985 ↔ 4326)
- **GeoPy 2.4+** — Geodésia (buffer 500m elipsoidal)
- **Plotly 5.22+** — Gráficos interativos
- **Folium 0.16+** / **streamlit-folium** — Mapas Leaflet fallback

### Frontend / WebGL
- **React 18** — Componentes UI
- **Deck.gl 8.9+** — Visualização WebGL 60fps (Scatterplot, Hexagon, Heatmap, GeoJson)
- **MapLibre GL 4.7+** — Basemaps vetoriais
- **Vite 5** — Build tool (UMD bundle)
- **TypeScript 5.3+** — Tipagem estática

### Qualidade e Observabilidade
- **Ruff 0.5+** — Lint/format (Rust)
- **MyPy 1.10+** — Type checking strict
- **Pandera 0.19+** — Schema validation DataFrames
- **Pytest 8+** — Testes unitários
- **OpenTelemetry** — Tracing distribuído
- **Prometheus / Grafana / Tempo / Loki / Pyroscope** — Stack observabilidade
- **Bandit / pip-audit** — Security scanning

### Documentação
- **MkDocs Material 9.8+** — Site docs
- **Mermaid** — Diagramas
- **Pygments** — Syntax highlighting

## Agradecimentos Especiais

- **Comunidade Open Source** — Pelo ecossistema de ferramentas geoespaciais Python
- **Desenvolvedores Deck.gl / MapLibre** — Pela visualização WebGL de alta performance
- **Equipe DuckDB** — Pelo motor analítico com suporte spatial nativo
- **Equipe Ruff / Astral** — Pelo linter mais rápido do mercado
- **Comunidade Streamlit** — Pelo framework que democratiza apps de dados
- **Provedores de Dados Abertos** — IBGE, CPRM, ANA, APAC, SEINFRA-PE, CONDEPE-FIDEM, Defesa Civil PE, Prefeitura do Cabo, NASA, ESA, JAXA, MapBiomas, Open-Meteo
- **FACEP** — Pelo apoio institucional à pesquisa aplicada
- **Dr. Renilson Ramos** — Pela orientação científica rigorosa e mentoria constante

---

## Licença

Este trabalho é licenciado sob **Apache License 2.0** — veja `LICENSE` e `docs/legal/license.md`.

Os dados incorporados mantêm suas licenças originais (ver seção "Provedores de Dados").

---

**ASI — Atlas de Suscetibilidade a Inundações v3.1**  
SIGWeb para análise de suscetibilidade a inundações em Cabo de Santo Agostinho, PE  
Desenvolvido no Brasil · Regido pela Lei Brasileira · Apache License 2.0