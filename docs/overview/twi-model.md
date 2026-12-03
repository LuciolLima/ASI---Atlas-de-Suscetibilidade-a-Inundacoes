# Modelo TWI — Fundamentação Teórica

## Equação Principal

$$TWI = \ln\left(\frac{a}{\tan \beta}\right)$$

| Variável | Descrição |
|----------|-----------|
| **a** | Área contribuinte específica (m²/m) — área upstream drenando para um dado ponto, dividida pela largura do contorno. Representa o volume de fluxo hídrico chegando à localização. |
| **tan β** | Tangente da declividade local — gradiente da superfície do terreno. Representa o potencial de drenagem gravitacional. |

## Interpretação Física

A relação entre estas variáveis é **inversamente proporcional à declividade**: **áreas planas com grandes bacias contribuintes upstream produzem valores altos de TWI**, indicando zonas de acúmulo natural de água. Terrenos íngremes com pequenas áreas contribuintes produzem valores baixos de TWI, indicando zonas de drenagem rápida e baixa retenção.

## Limiares de Classificação de Risco

| Código Classe | Intervalo TWI | Rótulo | Significado Hidrológico |
|---------------|---------------|--------|-------------------------|
| `MUITO_BAIXO` | TWI < 4.0 | Muito Baixo (Divisor) | Cumeadas ou declividades altas. Fluxo acelera sem retenção. |
| `BAIXO` | 4.0 – 8.0 | Baixo (Drenagem) | Zonas de dissipação. Escoamento sem retenção significativa em condições normais. |
| `MODERADO` | 8.0 – 12.0 | Moderado (Atenção) | Transição hidrológica. Poças e alagamentos localizados podem ocorrer em precipitação intensa. |
| `ALTO` | 12.0 – 16.0 | Alto (Potencial Alagamento) | Forte acumulação hidráulica. Capacidade de infiltração rapidamente excedida. |
| `CRITICO` | TWI ≥ 16.0 | Crítico (Saturação Imediata) | Zonas de convergência extrema de fluxo. Saturação quase certa em qualquer evento pluviométrico. |

## Referência Teórica

Baseado no trabalho seminal de **Beven & Kirkby (1979)** no framework **TOPMODEL**. O TWI é um índice geoformométrico amplamente utilizado em hidrologia de bacias para prever zonas de saturação do solo.

## Implementação no ASI

```python
# src/processing/data_loader.py
bins = [-1, 4.0, 8.0, 12.0, 16.0, 1000]
labels = ['MUITO_BAIXO', 'BAIXO', 'MODERADO', 'ALTO', 'CRITICO']
df['Classe_Risco_Cod'] = pd.cut(df['twi'], bins=bins, labels=labels)
df['Classe_Risco_Label'] = df['Classe_Risco_Cod'].map(CLASS_LABELS)
```

## Limitações Conhecidas

!!! warning "Atenção"
    - TWI é um **índice estático** baseado apenas em topografia
    - **Não considera** precipitação em tempo real, tipo de solo, cobertura vegetal, infraestrutura de drenagem
    - **Não substitui** modelos hidrodinâmicos 2D/1D para engenharia de detalhe
    - Uso recomendado: **triagem territorial, planejamento macro, pesquisa acadêmica**
