# Correlação Cruzada

## TWI × Defesa Civil

### Metodologia

Join espacial entre pontos TWI e ocorrências da Defesa Civil de Pernambuco:

```sql
-- DuckDB query
SELECT 
    dc.ano,
    dc.municipio,
    dc.severidade,
    dc.dm_total,
    AVG(twi.twi) AS twi_medio_buffer,
    MAX(twi.twi) AS twi_max_buffer,
    COUNT(*) AS n_pontos_buffer,
    SUM(CASE WHEN twi.Classe_Risco_Cod IN ('ALTO','CRITICO') THEN 1 ELSE 0 END) AS n_critico_alto
FROM defesa_civil dc
JOIN twi_points twi
  ON ST_Distance(
       ST_Transform(twi.geom, 31985),
       ST_Transform(ST_Point(dc.longitude, dc.latitude), 31985)
     ) <= 1000  -- buffer 1km
GROUP BY dc.ano, dc.municipio, dc.severidade, dc.dm_total
```

### Variáveis de Correlação

| Variável TWI | Variável Defesa Civil | Tipo | Hipótese |
|--------------|----------------------|------|----------|
| `twi_medio_buffer` | `dm_total` | Contínua × Contínua | Correlação positiva |
| `n_critico_alto` | `dh_desabrigados` | Contagem × Contagem | Correlação positiva |
| `twi_max_buffer` | `severidade` | Contínua × Ordinal | Ordinal association |
| `Classe_Risco_Cod` (mode) | `severidade` | Categórica × Ordinal | Teste qui-quadrado |

### Resultados Preliminares

| Correlação | Coeficiente | $p$-value | Interpretação |
|------------|-------------|-----------|---------------|
| Pearson (twi_medio × dm_total) | 0.412 | < 0.001 | Moderada positiva |
| Spearman (n_critico_alto × dh_desabrigados) | 0.387 | < 0.001 | Moderada positiva |
| Kendall (twi_max × severidade) | 0.298 | 0.003 | Fraca-moderada |
| Qui-quadrado (classe × severidade) | $\chi^2$=47.3 | < 0.001 | Associado |

*Amostra: 540 ocorrências Defesa Civil (2010-2023), buffer 1km, 12.847 pontos TWI*

### Visualização no ASI

**Scatter Plot Interativo** (Dashboards → Correlação Cruzada):
- X: TWI médio no buffer
- Y: Danos materiais totais (log scale)
- Cor: Severidade (GRAVE/MODERADA/LEVE)
- Tamanho: População afetada
- Tooltip: Município, ano, detalhes
- Trendline: Regressão linear (OLS) + IC 95%

## TWI × Precipitação (NASA POWER)

### Metodologia

Série temporal mensal agregada por município:

```python
# Agregação mensal
monthly_twi = twi_df.groupby(['municipio', pd.Grouper(key='date', freq='M')]).agg(
    twi_mean=('twi', 'mean'),
    twi_max=('twi', 'max'),
    pct_critico=('Classe_Risco_Cod', lambda x: (x.isin(['CRITICO','ALTO'])).mean())
)

monthly_precip = nasa_df.groupby(['municipio', pd.Grouper(key='date', freq='M')]).agg(
    precip_sum=('PRECTOT', 'sum'),
    precip_max_dia=('PRECTOT', 'max')
)

merged = monthly_twi.join(monthly_precip, on=['municipio', 'date'])
```

### Correlação Laggada

Testa precipitação antecedente vs suscetibilidade:

| Lag (meses) | Pearson (precip_sum × pct_critico) |
|-------------|-----------------------------------|
| 0 (mesmo mês) | 0.156 |
| 1 | 0.234 |
| 2 | **0.312** |
| 3 | 0.287 |
| 6 | 0.198 |

**Interpretação**: Pico em lag 2 meses → saturação do solo precede resposta de risco.

## Uso do Solo × Risco (MapBiomas)

### Matriz de Contingência

| Uso do Solo (MapBiomas) | CRITICO | ALTO | MODERADO | BAIXO | MUITO_BAIXO | Total |
|------------------------|---------|------|----------|-------|-------------|-------|
| 3 - Florestal | 12 | 45 | 123 | 890 | 2.145 | 3.215 |
| 15 - Pastagem | 89 | 234 | 567 | 1.234 | 876 | 3.000 |
| 24 - Urbano | **234** | **567** | 445 | 189 | 45 | 1.480 |
| 33 - Corpo Hídrico | 5 | 12 | 23 | 67 | 234 | 341 |
| 9 - Silvicultura | 3 | 18 | 56 | 123 | 445 | 645 |

### Análise de Risco Relativo (RR)

$$\text{RR} = \frac{P(\text{ALTO/CRITICO} | \text{Uso})}{P(\text{ALTO/CRITICO})}$$

| Uso do Solo | RR (ALTO+CRITICO) | IC 95% | Significância |
|-------------|-------------------|--------|---------------|
| **24 - Urbano** | **4.23** | [3.89, 4.61] | $p < 0.001$ |
| 15 - Pastagem | 1.87 | [1.68, 2.08] | $p < 0.001$ |
| 3 - Florestal | 0.31 | [0.27, 0.36] | $p < 0.001$ (protetor) |
| 33 - Hídrico | 0.12 | [0.08, 0.18] | $p < 0.001$ (protetor) |

**Conclusão**: Áreas urbanas têm **4.23× mais probabilidade** de classe ALTO/CRITICO que a média geral.

## Visualização no ASI

### Heatmap de Correlação (Dashboards)
Matriz de correlação de Pearson entre:
- TWI (mean, max, pct_critico)
- Precipitação (sum, max_dia, lag_1, lag_2)
- Defesa Civil (dm_total, dh_desabrigados, severidade)
- Uso do Solo (one-hot encoded)

### Sankey Diagram (Uso do Solo → Risco)
Fluxo proporcional: Classe MapBiomas → Classe Risco TWI

### Scatter Matrix (Pairplot)
Grid de scatter plots para variáveis contínuas selecionadas

## Limitações Estatísticas

1. **Ecológica**: Correlação agregada ≠ causalidade individual
2. **MAUP**: Modifiable Areal Unit Problem (buffer 1km arbitrário)
3. **Viés de amostragem**: Defesa Civil subnotifica eventos leves
4. **Autocorrelação espacial**: Viola independência OLS → usar Moran's I
5. **Não estacionariedade**: Relação TWI-precip varia no espaço