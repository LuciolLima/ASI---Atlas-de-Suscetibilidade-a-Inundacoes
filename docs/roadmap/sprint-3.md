# Sprint 3 — Multipage, PWA, Docs (Em Andamento)

## Objetivo
Migrar para arquitetura multipage Streamlit, adicionar PWA, documentação MkDocs completa.

## Entregas

| Item | Status | Descrição |
|------|--------|-----------|
| Multipage Streamlit | 🔄 | 6 páginas + Shared Shell (`src/sigweb/ui/shell.py`) |
| Página 1: Visão Geral | ✅ | Landing + health check + quick start |
| Página 2: Mapa Interativo | ✅ | Deck.gl + Folium fallback + controles |
| Página 3: Filtros Espaciais | ✅ | Bairro, TWI, temporal, camadas |
| Página 4: Diagnóstico Ponto | ✅ | Inspector drawer + buffer 500m + rosca |
| Página 5: Dashboards | ✅ | 6 módulos analytics + DTM |
| Página 6: API Hub | ✅ | IBGE/NASA/Open-Meteo integrados |
| Shared Shell | ✅ | `render_shell()` + tema global + state singleton |
| Global Preload | ✅ | Sidebar button carrega todos datasets |
| Error Boundaries | ✅ | Decorator `@with_error_boundary` em todas páginas |
| PWA | ✅ | Manifest + Service Worker + install prompt |
| MkDocs Material | ✅ | Site completo em `docs/` → GitHub Pages |
| Documentação Técnica | ✅ | 20+ páginas: overview, install, usage, APIs, methodology, quality, roadmap |

## Estrutura Multipage

```
pages/
├── 1_visao_geral.py
├── 2_mapa_interativo.py
├── 3_filtros_espaciais.py
├── 4_diagnostico_ponto.py
├── 5_dashboards.py
└── 6_api_hub.py
```

## Padrão de Página

```python
# pages/2_mapa_interativo.py
from src.sigweb.ui.shell import render_shell
from src.core.state import get_selection_state

def _render_content(state: SelectionState) -> None:
    with error_boundary("mapa"):
        # Conteúdo da página
        render_map_panel(state)

def main() -> None:
    state = get_selection_state()
    render_shell(
        page_title="Mapa Interativo",
        render_content=lambda: _render_content(state),
        show_sidebar=True,
    )

if __name__ == "__main__":
    main()
```

## PWA Features

| Feature | Implementação |
|---------|---------------|
| Manifest | `public/manifest.json` — name, icons, theme_color |
| Service Worker | `public/sw.js` — cache static + offline fallback |
| Install Prompt | `beforeinstallprompt` event → banner custom |
| Offline Support | Cache-first para assets, network-first para API |
| Update Notification | `registration.updatefound` → toast "Nova versão" |

## MkDocs Structure

```
docs/
├── index.md                    # Landing
├── overview/                   # Objetivos, TWI, Arquitetura
├── installation/               # Requisitos, Quick Start, Launcher
├── usage/                      # Interface, Mapa, Filtros, Diagnóstico, Dashboards, Export
├── apis/                       # IBGE SIDRA, NASA POWER, Open-Meteo
├── methodology/                # Teoria, ETL, Classificação, Correlação
├── data-sources/               # Brasileiras, Científicas, Institucionais
├── quality/                    # Gates, Lint, Types, Tests, CI/CD
├── roadmap/                    # Sprint 1-4
├── references/                 # Artigos, Links, Technical Docs
├── legal/                      # Licença, Termos PT/EN
├── credits.md                  # Créditos acadêmicos
├── assets/
│   ├── css/custom.css         # Tema ASI (tokens, dark/light)
│   └── js/custom.js           # Copy code, smooth scroll, external links
└── mkdocs.yml                 # Config Material + plugins
```

## Deploy

```yaml
# GitHub Actions → deploy-docs job
# Trigger: push to main (após todos jobs passarem)
# Output: https://luciollima.github.io/ASI---Atlas-de-Suscetibilidade-a-Inundacoes/
```

## Métricas

| Métrica | Target | Atual |
|---------|--------|-------|
| Páginas docs | 20+ | 20+ |
| Build docs time | < 60s | ~3s |
| Deploy latency | < 2 min | ~1 min |
| PWA Lighthouse | > 90 | Pendente |
| Multipage nav | < 100ms | ✅ Instant (preload) |

## Próximos Passos

1. **Validar PWA** — Lighthouse CI no pipeline
2. **Completar páginas faltantes** — Referências, Legal (Termos PT/EN)
3. **Testes E2E** — Playwright para fluxos críticos
4. **Analytics** — Google Analytics 4 no MkDocs