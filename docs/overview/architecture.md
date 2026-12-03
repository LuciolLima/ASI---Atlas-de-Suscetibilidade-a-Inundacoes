# Arquitetura do Sistema

## Visão Geral em Camadas

```mermaid
flowchart TB
    subgraph FRONTEND["Frontend (Browser)"]
        REACT[React Component<br/>Deck.gl + MapLibre<br/>WebGL 60fps]
        ST_UI[Streamlit Multipage<br/>6 páginas + Shell compartilhado]
        PWA[PWA<br/>Service Worker + Manifest]
        COMPS[Componentes Streamlit<br/>Atoms/Molecules/Organisms]
        STATE[State Machine<br/>SelectionState + EventOrigin]
    end

    subgraph BACKEND["Backend (Python/Streamlit Server)"]
        DATA[Data Layer<br/>DuckDB + Polars + GeoParquet]
        APIS[API Clients<br/>IBGE SIDRA, NASA POWER, Open-Meteo]
        ENGINE[Analytics Engine<br/>DuckDB Spatial Queries]
        STATE_B[State Machine<br/>SelectionState + EventOrigin]
    end

    subgraph STORAGE["Data Storage"]
        GPQ[GeoParquet<br/>twi_points, bairros, hidro, eventos, DC]
        CACHE[Cache Streamlit<br/>@st.cache_resource / @st.cache_data]
    end

    REACT -->|PostMessage Bridge| ST_UI
    ST_UI -->|Config + Dados| DATA
    ST_UI -->|Queries| APIS
    DATA -->|Sub-ms Spatial| ENGINE
    ST_UI -->|Cache| CACHE
    DATA -->|GeoParquet| GPQ
```

## Padrões Arquiteturais Principais

### 1. State Machine — Cross-Filter Sem Loops
- **Arquivo:** `src/core/state.py`
- **Padrão:** `SelectionState` + `EventOrigin` enum + debounce (150ms)
- **EventOrigins:** USER_MAP_CLICK, USER_MAP_BOX, USER_CHART_CLICK, USER_CHART_BRUSH, USER_TABLE_SELECT, USER_FILTER_CHANGE, PROGRAMMATIC
- **Regra:** Mesma origem + mesmos valores + dentro da janela de debounce = ignorado. Cliques NUNCA sofrem debounce.

### 2. Data Layer — DuckDB + Polars + GeoParquet
- **Arquivo:** `src/processing/data_layer.py`
- **Singleton:** `@st.cache_resource` + padrão singleton Python
- **Extensões:** `spatial` + índices RTREE em geometria
- **Queries:** Sub-ms via `ST_DWithin`, `ST_Intersects`, `ST_Distance`
- **Coordenadas:** WGS84 input → UTM 31985 para ops espaciais via `ST_Transform`

### 3. API Client Architecture
- **Base:** `src/api/base.py` — `APIClient` abstrata com retry, rate limiting, cache
- **Clients:** IBGE SIDRA (legacy `apisidra.ibge.gov.br`), NASA POWER, Open-Meteo
- **Validação:** Schemas Pandera em `src/api/schemas.py` com `validate_or_warn`
- **Cache:** Decorator `@streamlit_cache_data` com TTL configurável

### 4. Error Boundaries
- **Arquivo:** `src/core/error_boundary.py`
- **Padrão:** Context managers + decorators por seção (map, analytics, inspector, API hub)
- **Decorator:** `@with_error_boundary("section_name")` — preferido sobre context manager para page-level wrapping
- **Métricas:** Auto-incrementa contadores de erro por boundary
- **Fallback UI:** Configurável com botão retry

### 5. Multipage Architecture (Sprint 3)
- **Shared Shell:** `src/sigweb/ui/shell.py` — `render_shell(page_title, render_content, show_sidebar)` injeta tema global, PWA, state singleton, header/sidebar/footer
- **Estrutura Páginas:** `pages/` formato `N_name.py` (sem emojis); ruff ignora `N999` via `per-file-ignores`
- **Global Preload:** `render_preload_button()` no sidebar carrega todos datasets para `session_state` navegação instantânea
- **Padrão Página:** Cada página tem `_render_content(state: SelectionState)` + `main()` chamando `render_shell()`
- **Error Boundaries:** Todas páginas usam `@with_error_boundary("section")` decorator em `_render_content`
- **PWA Injection:** `_inject_pwa()` no shell adiciona manifest + service worker registration via HTML inline

### 6. Design System
- **Tokens:** `src/sigweb/ui/tokens.py` — dataclasses frozen para cores, espaçamento, tipografia
- **Theme Provider:** `src/sigweb/ui/theme.py` — gerador CSS variables + toggle dark/light
- **Componentes:** Atomic (Button, Input, Badge, Icon, Tooltip, Skeleton) → Molecular (ChartWrapper, FilterBar, DataTable, Toast) → Organisms (DeckMapPanel, Sidebar)
- **Acessibilidade:** WCAG 2.1 AA — reduced motion, high contrast, focus-visible, ARIA labels

### 7. React Map Component (AsiMap)
- **Build:** Vite + React 18 + TypeScript → UMD bundle
- **Entry:** `src/sigweb/map/src/main.tsx` (NÃO AsiMap.tsx — inclui bridge init)
- **Template:** `src/sigweb/map/public/AsiMap.html` (protegido de overwrite do Vite)
- **Bridge:** PostMessage via `window.sendToStreamlit` / `window.addEventListener('message')`
- **Props Injection:** Regex replace `__ASI_MAP_PROPS__` placeholder no template HTML
- **Zero External Deps:** deck.gl, maplibre-gl, aggregation-layers inlined via Rollup

## Pipeline de Dados

### Raw → Curated (GeoParquet)
- **Script:** `scripts/convert_to_parquet.py`
- **Input:** `data/raw/` (CSV, TXT, GeoJSON)
- **Output:** `data/curated/*.parquet` (compressão ZSTD)
- **Sistemas de Coordenadas:** UTM 31985 (SIRGAS 2000) para twi_points/bairros, WGS84 para eventos/hidro

### Integridade dos Dados
- **Checksums:** `scripts/generate_checksum.py` → `data/checksums.json` (SHA256)
- **Verificação:** `scripts/verify_checksums.py` chamado no startup do app em `app.py`
- **Validação:** `scripts/validate_data.py` com schemas Pandera

## Decisões Técnicas Chave

1. **IBGE SIDRA API:** Usa legacy `apisidra.ibge.gov.br` (v3 API retorna 503/500)
2. **Entry Point Vite:** Deve ser `main.tsx` para incluir inicialização do bridge
3. **Template Protection:** HTML templates em pastas `asi_*_templates/` para prevenir overwrite do Vite durante build
4. **Component Pattern:** `_get_inlined_map_html()` lê template + bundle + CSS, substitui tags link/script por conteúdo inline, injeta props via `json.dumps(ensure_ascii=False)` substituindo placeholder script
5. **Cache Invalidation:** Limpo a cada chamada `render_deck_gl_map`
6. **Zero Emojis:** Codebase usa identificadores texto-only profissionais; filenames de páginas Streamlit usam ASCII slugs

## Metas de Performance

| Métrica | Target | Atual |
|---------|--------|-------|
| Click Latency (P95) | < 50ms | 15ms |
| Ranking Query (P95) | < 100ms | ~30ms |
| Map FPS | 60fps | 60fps |
| Cache Hit Rate | > 90% | > 99% |
| Test Coverage | > 70% | 7/7 unit tests passing |

## Quality Gates (SIPCB)

- **Ruff:** line-length=100, target-version=py312, selects estritos
- **MyPy:** strict=true, warn_return_any, disallow_untyped_defs
- **Pandera:** Schemas para todos DataFrames geoespaciais
- **SHA256:** Checksums para todos assets de dados
- **Pytest:** 7 testes unitários passing
- **CI/CD:** 6 jobs (lint, type, test, build, security, deploy)
