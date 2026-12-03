# Fontes de Dados Institucionais

## Órgãos Públicos Brasileiros

### Federal

| Órgão | Sigla | Responsabilidade | Dados Fornecidos ao ASI |
|-------|-------|------------------|-------------------------|
| Instituto Brasileiro de Geografia e Estatística | IBGE | Censos, pesquisas, malhas territoriais, API SIDRA | Malha municipal, tabelas saneamento/população |
| Serviço Geológico do Brasil | CPRM | Geologia, recursos minerais, risco geológico | WFS geologia (planejado) |
| Agência Nacional de Águas e Saneamento Básico | ANA | Recursos hídricos, hidrologia, outorgas | Hidroweb (planejado) |
| Instituto Nacional de Pesquisas Espaciais | INPE | Monitoramento ambiental, queimadas, desmatamento | DETER/PRODES (planejado) |
| Centro de Previsão de Tempo e Estudos Climáticos | CPTEC/INPE | Previsão numérica, modelos climáticos | Dados de reanálise (planejado) |
| Empresa Brasileira de Pesquisa Agropecuária | EMBRAPA | Solos, zoneamento agrícola, aptidão | Mapa de solos (planejado) |
| Fundação Instituto Brasileiro de Geografia e Estatística | IBGE | (Ver acima) | - |

### Estadual (Pernambuco)

| Órgão | Sigla | Responsabilidade | Dados Fornecidos ao ASI |
|-------|-------|------------------|-------------------------|
| Agência Pernambucana de Águas e Clima | APAC | Monitoramento hidrológico, outorgas, alertas | Precipitação histórica, estações |
| Secretaria de Infraestrutura e Recursos Hídricos | SEINFRA-PE | Obras hídricas, drenagem, hidrografia | Hidrografia estadual (rios, canais) |
| Agência Estadual de Planejamento e Pesquisas | CONDEPE-FIDEM | Planejamento territorial, zoneamento | Zoneamento Cabo (planejado) |
| Defesa Civil de Pernambuco | DECEP-PE | Gestão de riscos, resposta a desastres | Histórico ocorrências, danos |
| Secretaria de Planejamento e Gestão | SEPLAG-PE | Planejamento estadual, dados abertos | Portal dados.pe.gov.br |
| Instituto Agronômico de Pernambuco | IPA | Pesquisa agropecuária, solos | Dados de solos (planejado) |

### Municipal (Cabo de Santo Agostinho)

| Órgão | Responsabilidade | Dados Fornecidos ao ASI |
|-------|------------------|-------------------------|
| Prefeitura Municipal do Cabo de Santo Agostinho | Gestão municipal | Limites bairros oficiais |
| Secretaria de Planejamento e Desenvolvimento Urbano | SEPLAND | Zoneamento, PDDU, cadastro imobiliário (planejado) |
| Secretaria de Infraestrutura | SEINFRA-CABO | Drenagem urbana, obras (planejado) |
| Defesa Civil Municipal | DECEC-CABO | Alertas locais, abrigos (planejado) |
| Secretaria de Meio Ambiente | SEMAM-CABO | Licenciamento, APPs (planejado) |

## Acordos e Termos de Uso

### Lei de Acesso à Informação (LAI) - Lei 12.527/2011

Base legal para solicitação de dados públicos não disponíveis em portais abertos:

```text
Modelo de solicitação LAI:
- Órgão: [Nome do órgão]
- Assunto: Solicitação de dados geoespaciais para pesquisa acadêmica
- Fundamento: Art. 7º, §1º, Lei 12.527/2011
- Especificação: [Descrição precisa do dataset]
- Formato preferencial: GeoJSON/Shapefile/CSV + metadados
- Finalidade: Pesquisa acadêmica - Atlas de Suscetibilidade a Inundações
- Instituição: FACEP - Faculdade de Ciências Educacionais de Pernambuco
- Pesquisador responsável: Lúcio Lima (orientador: Dr. Renilson Ramos)
```

### Termos de Uso por Órgão

| Órgão | Termo | Restrições Principais |
|-------|-------|----------------------|
| IBGE | Uso livre com citação | Não comercialização bruta; cita "Fonte: IBGE" |
| CPRM | Domínio público | Citação obrigatória |
| ANA | Acesso livre (Lei 9.984/2000) | Não redistribuição comercial |
| APAC | Termo de cessão específico | Uso não comercial; não redistribuição |
| SEINFRA-PE | CC-BY 4.0 | Atribuição; compartilhamento mesmo licença |
| CONDEPE-FIDEM | Uso livre | Citação fonte |
| Prefeitura Cabo | Uso interno pesquisa | Não publicação dados brutos; apenas resultados agregados |
| Defesa Civil PE | Dados públicos (LAI) | Citação fonte |
| NASA POWER | Domínio público (US Gov) | "NASA POWER" |
| Open-Meteo | CC-BY 4.0 | Atribuição + link |
| MapBiomas | CC-BY 4.0 | "MapBiomas" + versão coleção |
| SRTM | Domínio público (USGS/NASA) | "SRTM/NASA/USGS" |

## Fluxo de Aquisição de Dados

```mermaid
flowchart TD
    IDENT[Identificação\nNecessidade] --> PORTAL{Disponível\nem Portal?}
    PORTAL -->|Sim| DOWNLOAD[Download\nDireto]
    PORTAL -->|Não| LAI[Solicitação\nLAI]
    LAI --> RESPOSTA{Resposta\nem 20 dias?}
    RESPOSTA -->|Sim| RECEBIMENTO[Recebimento\nDados]
    RESPOSTA -->|Não| RECURSO[Recurso\nAdministrativo]
    RECURSO --> RECEBIMENTO
    DOWNLOAD --> VALIDA[Validação\nPandera]
    RECEBIMENTO --> VALIDA
    VALIDA --> ETL[Pipeline ETL]
    ETL --> CURATED[/data/curated/]
```

## Contatos Institucionais

| Órgão | Setor | Contato | Observação |
|-------|-------|---------|------------|
| IBGE | Coordenação de Geografia | geografia@ibge.gov.br | SIDRA: suporte.sidra@ibge.gov.br |
| APAC | Gerência de Monitoramento | monitoramento@apac.pe.gov.br | Precipitação histórica |
| SEINFRA-PE | Superintendência de Recursos Hídricos | srh@seinfra.pe.gov.br | Hidrografia |
| CONDEPE-FIDEM | Diretoria de Planejamento Territorial | dpt@condepefidem.pe.gov.br | Zoneamento |
| Defesa Civil PE | Centro de Operações | co.decivil@defesacivil.pe.gov.br | Ocorrências |
| Prefeitura Cabo | SEPLAND | seplan@cabo.pe.gov.br | Bairros, PDDU |
| NASA POWER | Langley Research Center | power-project@larc.nasa.gov | API support |
| Open-Meteo | Suporte | support@open-meteo.com | API support |
| MapBiomas | Secretaria Executiva | contato@mapbiomas.org | Dados coleção |

## Gestão de Credenciais

### Variáveis de Ambiente (`.env` - não versionado)

```bash
# API Keys (se necessário)
IBGE_SIDRA_API_KEY=
NASA_POWER_API_KEY=
OPEN_METEO_API_KEY=
APAC_API_TOKEN=
SEINFRA_API_TOKEN=

# Configurações
DATA_CACHE_TTL_HOURS=24
REQUEST_TIMEOUT_SECONDS=30
MAX_RETRIES=3
```

### Boas Práticas

1. **Nunca commit credenciais** — `.gitignore` inclui `.env*`
2. **Rotação periódica** — Chaves API a cada 90 dias
3. **Princípio menor privilégio** — Tokens somente leitura
4. **Auditoria** — Log de todas requisições externas
5. **Fallback** — Cache local para operação offline

## Conformidade LGPD (Lei 13.709/2018)

| Aspecto | Tratamento no ASI |
|---------|-------------------|
| Dados pessoais | **Não coletados** — apenas dados agregados/anonimizados |
| Dados sensíveis | **Não aplicável** — sem dados de saúde, origem racial, etc. |
| Consentimento | **Não necessário** — dados públicos (LAI) ou anonimizados |
| Direitos do titular | **N/A** — sem dados pessoais |
| DPO | **Não requerido** — não controlador de dados pessoais |
| Relatório de impacto | **Não requerido** — baixo risco |

**Nota**: O ASI processa exclusivamente dados geoespaciais agregados, estatísticos e ambientais de domínio público. Não há tratamento de dados pessoais identificáveis.