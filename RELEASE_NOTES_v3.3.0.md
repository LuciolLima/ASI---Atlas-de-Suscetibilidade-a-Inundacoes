# ASI — Atlas de Suscetibilidade a Inundações
## Release Notes v3.3.0 — "Multi-Source Data Hub & Comparative Analytics"

---

**Data da Release:** 17 de Dezembro de 2026  
**Tag Git:** `v3.3.0`  
**Commit Base:** HEAD (master)  
**Status:** Stable Release

---

## 🎯 Visão Geral

A versão **3.3.0** expande o **Hub de Dados Externos** com cobertura completa de **185 municípios de Pernambuco** em 5 fontes de dados, implementa **IVS Composto metodológico (IPEA)**, **ET0 Penman-Monteith + Balanço Hídrico**, novo cliente **IPEA Atlas Brasil**, e **Comparativo Multi-Fonte** com 4 análises integradas. Inclui sistema completo de **créditos/atribuição** na UI e documentação.

---

## 🏗️ Arquitetura de Dados Expandida

### Cobertura Territorial: 185 Municípios de PE
| Fonte | Status | Detalhes |
|-------|--------|----------|
| **IBGE SIDRA** | ✅ | `n6/all_pe` — População, saneamento, IVS consolidado |
| **Open-Meteo** | ✅ | Precipitação, temperatura, forecast 7d, ensemble |
| **NASA POWER** | ✅ | MERRA-2 + **ET0 Penman-Monteith** + Balanço Hídrico + Excedente Acumulado |
| **IPEA Atlas Brasil** | ✅ **NOVO** | IDHM, Renda per capita, Anos de estudo, Vulnerabilidade, Pobreza, Gini |
| **TWI Local** | ✅ | Sintético por região (RMR, Mata, Agreste, Sertão, São Francisco) |

**Consistência:** Todos os 5 datasets compartilham os mesmos 185 códigos IBGE (validação `validate='1:1'` no merge).

---

## 🧠 IVS Composto (Metodologia IPEA/IBGE)

**Arquivo:** `src/api/ibge_sidra.py` → `_calcular_ivs_composto()`  
**Dataset:** `data/curated/ivs_componentes_pe.parquet` (185 municípios)

| Dimensão | Peso | Indicadores |
|----------|------|-------------|
| **Renda** | 0.25 | Inverso log da renda média domiciliar per capita |
| **Educação** | 0.25 | % sem instrução, fundamental incompleto/completo, médio, superior |
| **Infraestrutura** | 0.30 | Saneamento adequado, água rede geral, esgoto rede geral |
| **Demográfica** | 0.20 | Densidade populacional, domicílios inadequados |

**Classificação IPEA:** CRÍTICA (≥70), ALTA (50-69), MODERADA (30-49), BAIXA (15-29), MUITO BAIXA (<15)

**Resultado v3.3:** 185 municípios | Média 50.2% | CRÍTICA: 4 | ALTA: 100 | MODERADA: 71 | BAIXA: 10 | MUITO BAIXA: 0

---

## 🌡️ NASA POWER — ET0 Penman-Monteith + Balanço Hídrico

**Arquivo:** `src/api/nasa_power.py` → `_calcular_et0_penman_monteith()` (FAO-56)

| Parâmetro | Implementação |
|-----------|---------------|
| **ET0** | Penman-Monteith FAO-56 completo (radiação, vento, temperatura, umidade, pressão) |
| **Balanço Hídrico Diário** | `P - ET0` (mm/dia) |
| **Excedente Hídrico Acumulado** | Soma expansiva de dias com balanço positivo |

**Validação:** Comparar com estações INMET (`apitempo.inmet.gov.br`) e CEMADEN (`api.cemaden.gov.br`) para calibração futura.

---

## 📊 IPEA Atlas Brasil — Novo Módulo

**Arquivo:** `src/api/ipea_atlas.py` (novo)  
**Dataset:** `data/curated/ipea_atlas_pe.parquet` (auto-gerado na primeira execução)

| Indicador | Descrição |
|-----------|-----------|
| **IDHM** | Índice de Desenvolvimento Humano Municipal (global, renda, educação, longevidade) |
| **Renda per capita** | Renda domiciliar per capita (R$) — Censo 2022 processado |
| **Anos de estudo** | Anos de estudo da população 18+ |
| **Vulnerabilidade IPEA** | Índice de vulnerabilidade social do Atlas |
| **Pobreza / Extrema pobreza** | % população em linhas de pobreza |
| **Gini** | Desigualdade de renda municipal |

**Substitui** dados sintéticos de renda/escolaridade que a API SIDRA não expõe no nível municipal (`n6/all` incompatível).

---

## 🔄 Comparativo Multi-Fonte (Nova Aba "Comparativo")

**Arquivo:** `src/api/charts.py` → `_render_comparativo_tab()`

| Aba | Análise | Fontes |
|-----|---------|--------|
| **📊 TWI × Precipitação** | Scatter TWI vs Precip média 30d (amostra 15 municípios), correlação Pearson, linha de tendência, série temporal 30d | TWI local + Open-Meteo + NASA POWER |
| **🔴 Vuln. Social × Risco Hidrológico** | Matriz IVS vs Score Hidrológico (umidade solo + precip + TWI), 4 quadrantes (CRÍTICO/ALTO/MODERADO/BAIXO), priorização Top 20 | IVS Composto + NASA POWER + TWI |
| **📈 Série Temporal Unificada** | Merge temporal Open-Meteo + NASA POWER por data, 4 subplots (Precip, Temp, Umidade Solo, Rad/Vento/Pressão), hover unificado | Open-Meteo + NASA POWER |
| **🚨 Alertas Compostos** | Regras multi-indicador (Precip > 30/50mm, Umidade > 80/90%, IVS Alto + Chuva, TWI Alto + Chuva), tabela alertas + resumo por município | Todas |

**Robustez:** Validação de colunas antes do merge, `validate='1:1'`, cache forçado (`_version="v2"`).

---

## 📜 Sistema de Créditos e Atribuição

### UI (Runtime)
**Arquivo:** `src/api/charts.py` → `render_credits_panel()`
- Expander "📜 Créditos e Atribuições de Dados" no sidebar/Hub
- Todos provedores categorizados: Geoespaciais, Socioeconômicos, Meteorológicos, Sensoriamento Remoto, Validação
- Tecnologias Open Source, Licenças, Botão para abrir `docs/credits.md`

### Documentação (Static)
**Arquivo:** `docs/credits.md` (expandido)

**Novas seções:**
- **IPEA Atlas Brasil** — IDHM, renda, educação, vulnerabilidade, API
- **IBGE Microdados Censo 2022** — Saneamento (D4-D9), rendimento, escolaridade, FTP
- **INMET** — BDMEP, API `apitempo.inmet.gov.br`, calibração ET0
- **CEMADEN** — Rede 1.500+ estações, API `api.cemaden.gov.br`, validação alertas
- **Licenças detalhadas** por provedor (Apache 2.0, CC-BY 4.0, domínio público, dados públicos)

---

## 🧹 Limpeza e Qualidade

| Item | Status |
|------|--------|
| **Removidos** | `municipios_pe_base.json`, `src/api/main.py`, `src/core/auth.py`, `src/processing/data_layer_postgis.py`, todos `__pycache__` |
| **Cache versionado** | `_version="v2"` (IVS), `_version="v1"` (IPEA) para forçar refresh |
| **Merge robusto** | Validação de colunas obrigatórias, `validate='1:1'`, error handling |
| **Testes unitários** | 7/7 passing |
| **Compilação** | `py_compile` OK em todos módulos modificados |

---

## 📁 Assets da Release v3.3.0

| Asset | Localização |
|-------|-------------|
| **Código Fonte** | `src/api/` (ibge_sidra, open_meteo, nasa_power, ipea_atlas, charts), `src/core/`, `src/sigweb/` |
| **Dados Curados** | `data/curated/ivs_componentes_pe.parquet`, `data/curated/twi_municipios_pe.parquet`, `data/curated/ipea_atlas_pe.parquet` (auto-gerado) |
| **Coordenadas** | `src/api/municipios_pe_coordenadas.json` (185 municípios geocodificados) |
| **Documentação** | `docs/credits.md`, `README.md`, `INSTRUCTIONS.md` |
| **Testes** | `tests/` (7 testes passando) |

---

## 🔗 Links Úteis

| Recurso | Link |
|---------|------|
| **Repositório GitHub** | https://github.com/LuciolLima/ASI---Atlas-de-Suscetibilidade-a-Inundacoes |
| **Landing Page (Produção)** | https://asi-homepage.netlify.app/ |
| **Aplicação SIGWeb (Streamlit Cloud)** | https://asi---atlas-de-suscetibilidade-a-inundacoes.streamlit.app/ |

---

## ✅ Checklist de Validação v3.3.0

- [x] 185 municípios consistentes em 5 fontes (IBGE, Open-Meteo, NASA POWER, IPEA, TWI)
- [x] IVS Composto IPEA (4 dimensões, classificação oficial) — 185 municípios
- [x] NASA POWER ET0 Penman-Monteith + Balanço Hídrico + Excedente Acumulado
- [x] IPEA Atlas Brasil — IDHM, Renda, Educação, Vulnerabilidade, Pobreza, Gini
- [x] Comparativo Multi-Fonte: 4 abas funcionais (TWI×Precip, IVS×Hidro, Série Temporal, Alertas)
- [x] Merge IVS+TWI+IPEA robusto (`validate='1:1'`, 21 colunas × 185 municípios)
- [x] Créditos/Atribuição na UI (`render_credits_panel`) + `docs/credits.md` expandido
- [x] Cache versionado para forçar refresh (`v2` IVS, `v1` IPEA)
- [x] Aviso explicativo na UI sobre limitação vulnerabilidade legada SIDRA
- [x] 7/7 testes unitários passing
- [x] Compilação `py_compile` OK em todos módulos
- [x] Limpeza: removidos arquivos temporários, `__pycache__`, scripts de desenvolvimento

---

## 🚀 Próximos Passos (Roadmap v3.4+)

| Área | Ideias |
|------|--------|
| **Saneamento Real (IBGE)** | Substituir por microdados Censo 2022 (FTP: `ftp.ibge.gov.br/Censos/Censo_Demografico_2022/`) |
| **Validação ET0** | Comparar com INMET (`apitempo.inmet.gov.br`) e CEMADEN (`api.cemaden.gov.br`) |
| **Cache NASA Histórico** | Pré-computar ET0/balanço 5+ anos em Parquet local |
| **API IPEA Real** | Download direto Atlas Brasil quando API pública estável |
| **Documentação Técnica** | MkDocs para docs versionados |

---

## 👨‍💻 Autoria

**Desenvolvedor:** Lúcio Luiz de Lima  
**Orientador:** Prof. Dr. Renilson Ramos (Mestre em Geografia)  
**Fomento:** FACEPE / CNPq — Bolsa de Iniciação Científica e Tecnológica  
**Contato:** [Lucio0x01@proton.me](mailto:Lucio0x01@proton.me) | [github.com/LuciolLima](https://github.com/LuciolLima)

---

> **Licença:** Apache License 2.0 + Termos de Uso próprios  
> **Lei Aplicável:** República Federativa do Brasil — Foro: Comarca de Recife/PE  
> **Versão do Documento:** 1.0 (17/12/2026)