# Sprint 1 — Fundação (Concluída)

## Objetivo
Estabelecer base arquitetural, pipeline de dados e qualidade de código.

## Entregas

| Item | Status | Descrição |
|------|--------|-----------|
| Arquitetura `src/` layout | ✅ | `src/` package com `core/`, `api/`, `processing/`, `sigweb/` |
| State Machine | ✅ | `SelectionState` + `EventOrigin` + debounce 150ms (7 testes) |
| Error Boundaries | ✅ | Context managers + decorators por seção |
| Design System v1 | ✅ | Tokens, Theme Provider, Atomic Components |
| Pipeline ETL | ✅ | Raw → Curated (Parquet ZSTD) + Pandera schemas |
| Checksums SHA256 | ✅ | Geração/verificação automática no startup |
| CI/CD Básico | ✅ | Ruff, MyPy, Pytest, Build, Security |
| DuckDB DataLayer | ✅ | Spatial extension + RTREE indexes |
| API Clients Base | ✅ | Retry, rate limit, cache, validação schema |

## Métricas

| Métrica | Valor |
|---------|-------|
| Testes unitários | 7/7 passing |
| Cobertura (state) | ~95% |
| Ruff errors | 0 (após fix) |
| MyPy errors | 0 (config) |
| Build time | ~3 min |
| Deploy time | ~1 min |

## Decisões Técnicas

1. **IBGE SIDRA**: API legada `apisidra.ibge.gov.br` (v3 retorna 503)
2. **Vite Entry**: `main.tsx` (não `AsiMap.tsx`) — inclui bridge init
3. **Zero External Deps**: deck.gl, maplibre-gl inlined no bundle UMD
4. **Template Protection**: HTMLs em `asi_*_templates/` — previne overwrite Vite
5. **Component Pattern**: `_get_inlined_map_html()` — regex replace link/script → inline