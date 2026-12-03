# Sprint 2 — Core Analytics & APIs (Concluída)

## Objetivo
Implementar engine analítica, APIs externas completas, observabilidade e acessibilidade.

## Entregas

| Item | Status | Descrição |
|------|--------|-----------|
| Analytics Engine | ✅ | DuckDB spatial queries (ST_DWithin, ST_Intersects, ranking IRA) |
| IBGE SIDRA Client | ✅ | Tabelas saneamento/população + cache 24h + schema Pandera |
| NASA POWER Client | ✅ | 15+ variáveis agrometeorológicas + gap filling |
| Open-Meteo Client | ✅ | Nowcasting 7d histórico + 7d forecast + ensemble models |
| API Hub UI | ✅ | Sidebar integrado com preview, join espacial, export |
| Observabilidade Stack | ✅ | Prometheus, Grafana, Tempo, Loki, Pyroscope, Alertmanager, OTel |
| OpenTelemetry Tracing | ✅ | Auto-instrumentação requests/urllib + spans custom |
| Métricas Prometheus | ✅ | Counters, gauges, histograms, export `/metrics` |
| Estrutured Logging | ✅ | JSON logs + correlation IDs + trace context |
| Health Checks | ✅ | `/health` endpoint + startup validation |
| WCAG 2.1 AA | ✅ | Contraste, reduced motion, high contrast, ARIA, focus visible |
| Design System v2 | ✅ | Molecules (ChartWrapper, FilterBar, DataTable, Toast) + Organisms |
| Dashboard Analytics | ✅ | 6 módulos: Composição, Frequência, Matriz, Ranking, Correlação, DTM |

## Métricas

| Métrica | Valor |
|---------|-------|
| Testes unitários | 7/7 (state apenas) |
| Click latency (P95) | 15ms |
| Ranking query (P95) | ~30ms |
| Map FPS | 60fps |
| Cache hit rate | > 99% |
| API response (cached) | < 50ms |
| API response (fresh) | < 2s |
| Observability uptime | 99.9% |

## Decisões Técnicas

1. **DuckDB Spatial**: UTM 31985 para ops geo, WGS84 para storage
2. **API Cache**: `@st.cache_data` TTL 24h (IBGE/NASA) / 1h (Open-Meteo)
3. **Rate Limiting**: Token bucket por client (IBGE: 30/min, NASA: 60/min, OM: 1000/min)
3. **OTel Sampling**: 100% dev, 10% prod (configurável)
4. **Alertas**: Prometheus rules → Alertmanager → email/Slack
5. **Acessibilidade**: Tokens semânticos garantem contraste; `prefers-reduced-motion` respeitado

## Dívida Técnica

| Item | Prioridade | Esforço |
|------|------------|---------|
| Expandir testes para ≥ 70% | Alta | Sprint 4 |
| Corrigir 322 Ruff errors | Alta | Em andamento |
| Corrigir 116 MyPy errors | Alta | Em andamento |
| Stubs locais (streamlit, folium, plotly) | Média | Sprint 4 |
| Type aliases domínio (`src/core/types.py`) | Média | Sprint 4 |