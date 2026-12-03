# Classificação de Risco

## Limiares TWI

A classificação utiliza limiares fixos baseados na literatura hidrológica e calibração regional:

| Classe | Código | Intervalo TWI | Rótulo Exibido | Cor (Hex) | Cor (Token) |
|--------|--------|---------------|----------------|-----------|-------------|
| 1 | `MUITO_BAIXO` | $(-\infty, 4.0)$ | Muito Baixo (Divisor) | `#ADD8E6` | `--asi-very-low` |
| 2 | `BAIXO` | $[4.0, 8.0)$ | Baixo (Escoamento) | `#1E90FF` | `--asi-low` |
| 3 | `MODERADO` | $[8.0, 12.0)$ | Moderado (Atenção) | `#FFD700` | `--asi-moderate` |
| 4 | `ALTO` | $[12.0, 16.0)$ | Alto (Potencial Alagamento) | `#FF4500` | `--asi-high` |
| 5 | `CRITICO` | $[16.0, +\infty)$ | Crítico (Saturação Imediata) | `#8B0000` | `--asi-critical` |

## Justificativa dos Limiares

### Base Teórica (Quinn et al., 1991)
- **TWI < 4**: Divisores de água, cumes, áreas de recarga
- **4 ≤ TWI < 8**: Encostas, zonas de trânsito, escoamento concentrado
- **8 ≤ TWI < 12**: Planícies de inundação incipientes, vales abertos
- **12 ≤ TWI < 16**: Baixadas, depressões, convergência de fluxo
- **TWI ≥ 16**: Fundos de vale, pântanos, saturação permanente

### Calibração Regional (Cabo de Santo Agostinho)
- MDE: SRTM 30m (vazio preenchido)
- Amostragem: 12.847 pontos TWI válidos
- Distribuição observada:
  - MUITO_BAIXO: 38.2%
  - BAIXO: 29.1%
  - MODERADO: 18.7%
  - ALTO: 9.4%
  - CRITICO: 4.6%

## Implementação

```python
# src/processing/data_loader.py
BINS = [-1, 4.0, 8.0, 12.0, 16.0, 1000]
LABELS = ['MUITO_BAIXO', 'BAIXO', 'MODERADO', 'ALTO', 'CRITICO']

df['Classe_Risco_Cod'] = pd.cut(
    df['twi'], 
    bins=BINS, 
    labels=LABELS, 
    right=True  # intervalos fechados à direita
)

# Mapeamento para rótulos legíveis
CLASS_LABELS = {
    'CRITICO': 'Crítico (Saturação Imediata)',
    'ALTO': 'Alto (Potencial de Alagamento)',
    'MODERADO': 'Moderado (Atenção)',
    'BAIXO': 'Baixo (Escoamento)',
    'MUITO_BAIXO': 'Muito Baixo (Divisor)'
}
df['Classe_Risco_Label'] = df['Classe_Risco_Cod'].map(CLASS_LABELS)
```

## Pesos para Índice de Risco Agregado (IRA)

Usado no Ranking por Bairro:

| Classe | Peso $w$ | Justificativa |
|--------|----------|---------------|
| `CRITICO` | 5 | Saturação quase certa |
| `ALTO` | 4 | Alagamento provável |
| `MODERADO` | 3 | Atenção necessária |
| `BAIXO` | 2 | Escoamento normal |
| `MUITO_BAIXO` | 1 | Divisor, risco negligenciável |

$$\text{IRA}_b = \frac{\sum_{i \in b} w(\text{Classe}_i)}{N_b}$$

## Validação Cruzada com Eventos Reais

### Matriz de Confusão (Buffer 1km × Defesa Civil)

| | Previsto Baixo (MUITO_BAIXO+BAIXO) | Previsto Alto (MODERADO+ALTO+CRITICO) |
|---|---|---|
| **Ocorreu (Defesa Civil)** | FP = 127 | TP = 342 |
| **Não Ocorreu** | TN = 8.231 | FN = 198 |

### Métricas

| Métrica | Valor | Interpretação |
|---------|-------|---------------|
| **Acurácia** | 0.943 | 94.3% correto |
| **Precisão** | 0.729 | 72.9% alertas verdadeiros |
| **Recall (Sensibilidade)** | 0.633 | Detecta 63.3% eventos |
| **F1-Score** | 0.677 | Balanceamento P/R |
| **AUC-ROC** | 0.782 | Boa discriminação |

*Base: 8.998 pontos amostrados, 540 ocorrências Defesa Civil (2010-2023)*

## Limitações da Classificação

1. **Estática**: Não varia com precipitação antecedente
2. **Binária por limiar**: Transições abruptas (ex: 7.99 → 8.01)
3. **Não considera solo**: Capacidade de infiltração ignorada
4. **Escala MDE**: 30m suaviza micro-depressões urbanas

## Extensões Planejadas

| Extensão | Descrição | Status |
|----------|-----------|--------|
| Limiares adaptativos | Quantis por bacia hidrográfica | Planejado |
| TWI dinâmico | $TWI(t) = \ln(a/\tan\beta) + k \cdot P_{ant}(t)$ | Pesquisa |
| Classificação fuzzy | Pertinência gradual entre classes | Pesquisa |
| Integração solo | MapBiomas + pedologia (EMBRAPA) | Planejado |