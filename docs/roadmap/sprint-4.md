# Sprint 4 — Validação, Expansão, Produção (Planejado)

## Objetivo
Validação científica rigorosa, expansão geográfica, hardening produção, publicação acadêmica.

## Entregas Planejadas

### 1. Validação Científica Rigorosa

| Item | Descrição | Métrica de Sucesso |
|------|-----------|-------------------|
| Validação Sentinel-1 SAR | Comparação extensão inundação real vs classes CRITICO/ALTO | AUC > 0.85 |
| Validação IBGE Censo 2022 | Índice vulnerabilidade social × risco TWI | Correlação significativa (p < 0.05) |
| Análise de Sensibilidade | Variação MDE (SRTM vs ALOS vs COP DEM) | Estabilidade classificação > 90% |
| Limiares Adaptativos | Quantis por bacia hidrográfica vs fixos | Melhoria F1-score > 5% |
| TWI Probabilístico | Monte Carlo incerteza MDE → intervalos confiança | Cobertura 95% IC |

### 2. Expansão Geográfica

| Escala | Municípios | Dados Necessários | Esforço |
|--------|------------|-------------------|---------|
| **RMR** (Região Metropolitana Recife) | 14 municípios | MDE, bairros, hidrografia, Defesa Civil | Médio |
| **Estado PE** | 185 municípios | Malha municipal + APAC estações | Alto |
| **Nordeste** | 9 estados | Dados nacionais (IBGE, ANA, CPRM) | Muito Alto |

### 3. Hardening Produção

| Área | Ações | Critério |
|-------|-------|----------|
| **Testes** | Expandir cobertura ≥ 70% (unit + integration + E2E) | `pytest --cov-fail-under=70` |
| **Performance** | Benchmark queries DuckDB (P95 < 50ms) | `pytest-benchmark` no CI |
| **Segurança** | Bandit 0 high/critical + pip-audit 0 critical | CI gate |
| **Observabilidade** | Dashboards Grafana (latência, erros, cache, API) | 4 dashboards operacionais |
| **Alertas** | Regras Prometheus (latência P99, erro rate, cache miss) | < 5 min detecção |
| **Backup/Restore** | Scripts backup `data/curated/` + restore testado | RTO < 1h, RPO < 24h |

### 4. Novas Features

| Feature | Descrição | Valor |
|---------|-----------|-------|
| **Cenários Climáticos** | CMIP6 projections (SSP2-4.5, SSP5-8.5) → TWI futuro | Planejamento 2030/2050 |
| **API Pública** | FastAPI `/v1/twi`, `/v1/risk`, `/v1/events` | Integração sistemas municipais |
| **Relatórios Automáticos** | PDF técnico mensal (Jinja2 + WeasyPrint) | Gestores municipais |
| **Mobile App** | PWA → TWA (Trusted Web Activity) Play Store | Uso campo offline |
| **Multi-idioma** | PT/EN/ES (i18n via `gettext` ou `babel`) | Cooperação internacional |

### 5. Publicação Acadêmica

| Produto | Target | Prazo |
|---------|--------|-------|
| **Artigo Principal** | *Journal of Hydrology* / *Water Resources Research* | Q2 2025 |
| **Artigo Metodologia** | *Computers & Geosciences* / *Environmental Modelling & Software* | Q3 2025 |
| **Dataset** | Zenodo / Figshare (DOI) + metadados FAIR | Q1 2025 |
| **Código** | Zenodo (DOI) + GitHub release v4.0 | Q2 2025 |
| **Tese/Dissertação** | FACEP — Mestrado/Doutorado | Conforme cronograma |

## Cronograma Estimado

| Trimestre | Foco Principal | Entregas-Chave |
|-----------|----------------|----------------|
| Q1 2025 | Validação + Testes | Validação SAR, Cobertura 70%, Artigo submetido |
| Q2 2025 | Expansão RMR + API | 14 municípios, FastAPI v1, Dataset Zenodo |
| Q3 2025 | Estado PE + Hardening | 185 municípios, Grafana dashboards, Alertas |
| Q4 2025 | Nordeste + Publicação | 9 estados, Artigos publicados, Tese defendida |

## Riscos e Mitigação

| Risco | Probabilidade | Impacto | Mitigação |
|-------|---------------|---------|-----------|
| Dados Sentinel-1 indisponíveis | Média | Alto | Fallback: Sentinel-2 optical + NDWI |
| API IBGE instável | Alta | Médio | Cache 24h + fallback local |
| Escala estadual performance | Média | Alto | Particionamento DuckDB + índices |
| Publicação rejeitada | Baixa | Médio | Plano B: periódicos alternativos |
| Falta recursos computacionais | Baixa | Alto | Cloud credits (AWS/GCP/Azure research) |

## Recursos Necessários

| Recurso | Especificação | Custo Estimado |
|---------|---------------|----------------|
| Compute (Validação SAR) | 16 vCPU, 64GB RAM, 500GB SSD | AWS r6g.4xlarge ~ $0.50/h |
| Storage (Expansão) | 50GB Parquet + 10GB raw | S3 ~ $1.25/mês |
| CI/CD Minutes | 50.000 min/mês | GitHub Actions (incluído) |
| Domínio/SSL | `asi-atlas.org` + wildcard SSL | ~$50/ano |
| Publicação (APC) | 2-3 artigos open access | $2.000-5.000 cada |

## Critérios de Sucesso Sprint 4

| Critério | Métrica | Target |
|----------|---------|--------|
| Validação científica | AUC SAR vs TWI | > 0.85 |
| Cobertura testes | pytest-cov | ≥ 70% |
| Performance | Query P95 | < 50ms |
| Disponibilidade | Uptime produção | 99.9% |
| Publicação | Artigos aceitos | ≥ 2 |
| Adoção | Municípios usando | ≥ 5 |
| Dataset FAIR | DOI + metadados | 100% |