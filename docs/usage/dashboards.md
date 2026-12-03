# Dashboards Analíticos

Os dashboards fornecem visão agregada e estatística dos dados de suscetibilidade.

## Composição Proporcional

**Gráfico**: Pizza (donut, hole=0.4)

**Dados**: `df['Classe_Risco_Cod'].value_counts()`

**Eixos**: 
- Labels: CRITICO, ALTO, MODERADO, BAIXO, MUITO_BAIXO
- Values: Contagem absoluta
- Cores: Tokens semânticos

**Interpretação**: Proporção territorial de cada classe de risco. Dominância de MUITO_BAIXO/BAIXO esperada em áreas não urbanas.

## Distribuição de Frequência (TWI)

**Gráfico**: Histograma (40 bins)

**Dados**: `df['twi']`

**Eixos**:
- X: Valor TWI contínuo
- Y: Frequência absoluta
- Linhas verticais: Limiares (4, 8, 12, 16)

**Interpretação**: Assimetria à direita = predominância de áreas secas. Cauda longa = zonas de saturação extrema.

## Matriz de Uso do Solo × Risco

**Gráfico**: Barras horizontais empilhadas

**Dados**: `df.groupby(['Uso_Solo_Desc', 'Classe_Risco_Cod']).size()`

**Eixos**:
- Y: Classes de uso do solo (MapBiomas)
- X: Contagem empilhada por classe de risco
- Legenda: CRITICO → MUITO_BAIXO

**Interpretação**: Correlação entre antropização (Infraestrutura Urbana, Pastagem) e classes de risco elevado.

## Ranking IRA por Bairro

**Índice de Risco Agregado (IRA)**:

$$\text{IRA}_b = \frac{\sum_{i \in b} w(\text{Classe}_i)}{N_b}$$

| Classe | Peso $w$ |
|--------|----------|
| CRITICO | 5 |
| ALTO | 4 |
| MODERADO | 3 |
| BAIXO | 2 |
| MUITO_BAIXO | 1 |

**Gráfico**: Barras horizontais ordenadas (maior → menor)

**Filtro**: Apenas bairros com $N_b \geq 10$ amostras (significância estatística)

## Correlação Cruzada: TWI × Defesa Civil

**Gráfico**: Scatter + regressão linear

**Dados**: Join espacial entre `twi_points` (buffer 1km) e `defesacivil_pe_consolidado`

**Eixos**:
- X: TWI médio no buffer
- Y: `dm_total` (danos materiais totais) ou contagem de ocorrências
- Cor: Severidade (GRAVE/MODERADA/LEVE)
- Tamanho: População afetada

**Métricas**: Coeficiente de Pearson $r$, $p$-value, $R^2$

**Interpretação**: Validação empírica do modelo TWI contra ocorrências reais.

## Fundamentação Teórica (DTM) {#documentacao-tecnica-dtm}

Botão "Exibir Fundamentação Teórica" em cada aba:
- Texto técnico referenciado (LaTeX renderizado)
- Baseado em Beven & Kirkby (1979), TOPMODEL framework
- Disponível apenas em `tech_mode = True` (sidebar)

## Exportação de Dashboards

- **PNG**: `st.download_button` com `fig.to_image(format="png")`
- **HTML**: `fig.to_html(include_plotlyjs="cdn")` → arquivo standalone
- **CSV**: Dados agregados subjacentes (`;` sep, `,` decimal)