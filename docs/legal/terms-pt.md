# Termos de Uso (Português)

**Versão 3.1 — Vigente a partir de 02/12/2024**

## 1. Objeto

Estes Termos de Uso regulam o acesso e utilização do **ASI — Atlas de Suscetibilidade a Inundações** ("Sistema", "Plataforma", "ASI"), sistema de informação geográfica web para análise de suscetibilidade a inundações no município de Cabo de Santo Agostinho, Pernambuco, Brasil, desenvolvido por **Lúcio Lima** sob orientação do **Dr. Renilson Ramos** (FACEP — Faculdade de Ciências Educacionais de Pernambuco).

## 2. Natureza do Sistema

### 2.1 Finalidade Educacional e Científica
O ASI é um instrumento **educacional e científico** destinado a:
- Apoio à pesquisa acadêmica em geomorfologia, hidrologia e planejamento territorial
- Desenvolvimento de alfabetização espacial e pensamento geoespacial
- Subsídio a estudos de planejamento territorial e gestão de riscos
- Demonstração de tecnologias web geoespaciais modernas

### 2.2 Não Operacional
**O ASI NÃO É UM SISTEMA OPERACIONAL DE EMERGÊNCIA.**
- Não deve ser usado para decisões de evacuação
- Não deve ser usado para alerta de população em tempo real
- Não deve ser usado para gestão de crise ou resposta a desastres
- Não substitui sistemas oficiais de monitoramento e alerta (CEMADEN, Defesa Civil, CPRM, ANA)

## 3. Fontes de Dados e Licenciamento

O ASI incorpora dados de domínio público e dados abertos de múltiplas fontes:

| Provedor | Dados | Licença |
|----------|-------|---------|
| IBGE | Malhas territoriais, SIDRA | Domínio público / LAI |
| CPRM | Geologia, risco geológico | Domínio público |
| ANA | Hidrologia, bacias | Acesso livre (Lei 9.984/2000) |
| APAC | Precipitação histórica | Uso não comercial + termo |
| SEINFRA-PE | Hidrografia estadual | CC-BY 4.0 |
| CONDEPE-FIDEM | Zoneamento | Uso livre |
| Defesa Civil PE | Ocorrências, danos | Dados públicos (LAI) |
| Prefeitura Cabo | Bairros oficiais | Uso interno pesquisa |
| MapBiomas | Uso/cobertura solo | CC-BY 4.0 |
| NASA POWER | Agrometeorologia (MERRA-2) | Domínio público (US Gov) |
| Open-Meteo | Forecast + histórico | CC-BY 4.0 |
| SRTM/NASA | MDE 30m | Domínio público |

O uso destes dados no ASI respeita os termos de cada provedor. O usuário é responsável por verificar e cumprir os termos originais ao reutilizar dados extraídos do ASI.

## 4. Isenção de Responsabilidade

### 4.1 Dados "Como Estão" (AS IS)
Todos os dados, mapas, análises, índices e visualizações são fornecidos **"como estão" (AS IS)** e **"conforme disponíveis" (AS AVAILABLE)**, sem garantias de qualquer natureza, expressas ou implícitas, incluindo, mas não se limitando a:
- Precisão, exatidão ou completude
- Adequação para qualquer finalidade específica
- Atualidade ou tempestividade
- Continuidade ou disponibilidade ininterrupta
- Ausência de erros, omissões, vírus ou componentes prejudiciais

### 4.2 Limitações Metodológicas
O usuário reconhece e aceita as seguintes limitações inerentes ao modelo TWI:
- **Estático**: Baseado apenas em topografia; não considera precipitação em tempo real, tipo de solo, cobertura vegetal, infraestrutura de drenagem, uso do solo atual
- **Escala**: MDE SRTM 30m suaviza micro-depressões urbanas e feições locais
- **Limiares**: Classificação usa limiares fixos (4, 8, 12, 16) — transições abruptas; não captura gradientes contínuos
- **Validação**: Correlação com eventos reais (Defesa Civil) apresenta AUC ~0.78 — não determina causalidade
- **Não substitui** modelos hidrodinâmicos 2D/1D para engenharia de detalhe

### 4.3 Uso por Conta e Risco
O uso do ASI é **por conta e risco exclusivo do usuário**. Os desenvolvedores, orientadores, instituição (FACEP) e provedores de dados **não se responsabilizam** por:
- Decisões tomadas com base no ASI
- Danos diretos, indiretos, incidentais, consequenciais ou punitivos
- Perdas de dados, lucros cessantes, interrupção de negócios
- Quaisquer consequências legais, regulatórias ou administrativas

## 5. Obrigações do Usuário

Ao acessar o ASI, o usuário compromete-se a:
- **Não usar** para fins operacionais de emergência ou decisões de vida/morte
- **Validar independentemente** qualquer informação antes de uso crítico
- **Citar a fonte** ao publicar resultados baseados no ASI
- **Respeitar** os termos de licença dos provedores de dados originais
- **Não realizar** engenharia reversa, descompilação ou extração em massa automatizada que sobrecarregue os servidores
- **Não violar** leis aplicáveis, incluindo LGPD (Lei 13.709/2018) e LAI (Lei 12.527/2011)

## 6. Propriedade Intelectual

### 6.1 Código Fonte
O código fonte do ASI é licenciado sob **Apache License 2.0** — ver `LICENSE` e `docs/legal/license.md`.

### 6.2 Dados Derivados
Dados processados, classificações TWI, índices calculados e visualizações geradas pelo ASI são obra derivada dos dados de entrada. O usuário pode utilizá-los conforme os termos das licenças originais dos dados de entrada e da Apache 2.0.

### 6.3 Marca "ASI"
"ASI — Atlas de Suscetibilidade a Inundações" e logotipos associados são marcas do projeto. Uso nominativo para citação é permitido; uso comercial requer autorização prévia por escrito.

## 7. Privacidade e Dados Pessoais

### 7.1 Nenhuma Coleta
O ASI **não coleta, armazena ou processa dados pessoais identificáveis** (PII). Não há:
- Cadastro de usuários
- Cookies de rastreamento
- Analytics de identificação individual
- Formulários de contato com dados sensíveis

### 7.2 Logs Técnicos
Apenas logs técnicos anonimizados são gerados para:
- Monitoramento de performance (latência, erros, cache)
- Auditoria de segurança (acessos, tentativas de abuso)
- Métricas de uso agregado (páginas visitadas, funcionalidades usadas)

Estes logs não permitem identificação individual e são retidos por no máximo 90 dias.

### 7.3 LGPD
Por não tratar dados pessoais, o ASI **não se enquadra** como controlador ou operador sob a LGPD (Lei 13.709/2018). Não há necessidade de consentimento, DPO, relatório de impacto ou atendimento a direitos do titular.

## 8. Disponibilidade e Suporte

### 8.1 Sem Garantia de Disponibilidade
O ASI é fornecido sem SLA (Service Level Agreement). Pode haver:
- Interrupções para manutenção
- Indisponibilidade de APIs externas (IBGE, NASA, Open-Meteo)
- Atualizações que quebrem compatibilidade
- Descontinuação sem aviso prévio

### 8.2 Suporte Comunitário
Suporte é fornecido **voluntariamente** via:
- GitHub Issues: `https://github.com/LuciolLima/ASI---Atlas-de-Suscetibilidade-a-Inundacoes/issues`
- Documentação: `https://luciolima.github.io/ASI---Atlas-de-Suscetibilidade-a-Inundacoes/`
- Email acadêmico: orientador@facep.br

Não há suporte comercial, SLA de resposta ou compromisso de correção de bugs.

## 9. Alterações aos Termos

Estes Termos podem ser atualizados a qualquer momento. A versão vigente estará sempre disponível em `docs/legal/terms-pt.md` no repositório oficial. O uso contínuo após alterações constitui aceitação dos novos termos.

## 10. Lei Aplicável e Foro

Estes Termos são regidos pela **lei brasileira** (Lei 12.527/2011 — LAI, Lei 13.709/2018 — LGPD, Lei 9.610/1998 — Direitos Autorais, Código Civil).

**Foro eleito**: **Comarca de Recife/PE**, com renúncia expressa a qualquer outro, por mais privilegiado que seja.

## 11. Disposições Gerais

- Se qualquer cláusula for considerada inválida ou inexequível, as demais permanecerão em vigor.
- A não exigência de qualquer direito não constitui renúncia.
- Estes Termos constituem o acordo integral entre o usuário e os desenvolvedores.
- Dúvidas: consulte a documentação técnica ou abra uma Issue no GitHub.

---

**Desenvolvedor**: Lúcio Lima  
**Orientador**: Dr. Renilson Ramos (FACEP)  
**Instituição**: Faculdade de Ciências Educacionais de Pernambuco  
**Repositório**: `https://github.com/LuciolLima/ASI---Atlas-de-Suscetibilidade-a-Inundacoes`  
**Documentação**: `https://luciolima.github.io/ASI---Atlas-de-Suscetibilidade-a-Inundacoes/`  
**Contato**: lucio.lima@facep.br