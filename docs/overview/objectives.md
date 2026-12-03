# Objetivos do ASI

O projeto ASI foi concebido em torno de cinco objetivos científicos e técnicos primários:

## 1. Modelagem Espacial de Suscetibilidade a Inundações

Aplicar o **Topographic Wetness Index (TWI)** como descritor físico primário para quantificar a predisposição natural do terreno ao acúmulo hídrico, identificando áreas de saturabilidade crítica dentro da área de estudo.

## 2. Design de Pipeline ETL Geoespacial Robusto

Construir um pipeline de engenharia de dados reprodutível, capaz de:
- Ingerir tabelas de atributos geoespaciais brutas
- Reprojetar sistemas de coordenadas de UTM SIRGAS 2000 (EPSG:31985) para WGS84 (EPSG:4326)
- Aplicar classificação condicional de risco
- Carregar o dataset processado em um motor de visualização interativo

## 3. Interface Cartográfica Interativa Acessível

Entregar uma aplicação GIS 100% baseada em navegador que permite usuários explorar padrões de suscetibilidade **sem requerer software GIS desktop** (ArcGIS, QGIS, etc.), democratizando o acesso a ferramentas de análise espacial.

## 4. Diagnósticos Espaciais Multicamadas

Habilitar:
- Diagnóstico em nível de ponto
- Análise de proximidade baseada em buffer (raio 500m)
- Detecção de clustering de risco por bairro

Fornecendo inteligência hidrológica granular além da simples visualização de mapas.

## 5. Contribuição Acadêmica para Planejamento Territorial

Fornecer base empírica e reprodutível para discussões sobre:
- Risco de inundação urbana
- Planejamento de uso do solo
- Políticas de infraestrutura em municípios costeiros e semi-urbanos de Pernambuco

---

## Métricas de Sucesso

| Objetivo | KPI | Target |
|----------|-----|--------|
| Modelagem TWI | Cobertura área de estudo | 100% Cabo de Santo Agostinho |
| Pipeline ETL | Taxa de sucesso automatizado | > 99% |
| Interface | Latência clique (P95) | < 50ms |
| Interface | FPS mapa WebGL | 60fps |
| Diagnósticos | Buffer geodésico preciso | ✓ GeoPy ellipsoidal |
| Qualidade | Cobertura testes | > 70% |
| Qualidade | CI/CD jobs passing | 6/6 |
