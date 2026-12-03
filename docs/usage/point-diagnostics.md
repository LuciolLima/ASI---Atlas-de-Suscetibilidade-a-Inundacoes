# Diagnóstico de Ponto

O diagnóstico de ponto fornece análise geoestatística granular ao clicar em uma localização no mapa.

## Fluxo de Interação

```mermaid
flowchart TD
    CLICK[Click no Mapa] --> EXTRACT[Extrair lat/lon]
    EXTRACT --> STATE[Update SelectionState]
    STATE --> QUERY[Query DuckDB buffer 500m]
    QUERY --> STATS[Calcular estatísticas]
    STATS --> RENDER[Render Inspector]
```

## Inspector Lateral (Drawer)

Aparece ao clicar em um ponto (lado direito do mapa):

### Card de Risco Principal
- **Classe**: Badge colorido (CRITICO/ALTO/MODERADO/BAIXO/MUITO_BAIXO)
- **TWI**: Valor numérico com 2 casas decimais
- **Coordenadas**: Lat/Lon (WGS84, 6 casas decimais)
- **Bairro**: Nome do bairro (se dentro de limite municipal)

### Buffer 500m (Geoestatístico)
Cálculo geodésico elipsoidal via GeoPy:

```python
from geopy.distance import geodesic

buffer_geom = geodesic(meters=500).destination((lat, lon), bearing)
# Bearing: 0°, 90°, 180°, 270° → bounding box aprox.
```

Query DuckDB:
```sql
SELECT *
FROM twi_points
WHERE ST_Distance(
    ST_Transform(geom, 31985),
    ST_Transform(ST_Point(?, ?), 31985)
) <= 500
```

### Gráfico de Rosca (Distribuição no Buffer)
- **Dados**: Contagem de pontos por `Classe_Risco_Cod` no buffer
- **Tipo**: Donut chart (Plotly, hole=0.4)
- **Cores**: Tokens semânticos (--asi-critical, --asi-high, etc.)
- **Tooltip**: Classe, quantidade, porcentagem

### Métricas Agregadas
| Métrica | Descrição |
|---------|-----------|
| Média TWI | Média aritmética dos pontos no buffer |
| Mediana TWI | Percentil 50 |
| Desvio Padrão | Variabilidade local |
| Contagem | N pontos no buffer |
| Classe Dominante | Moda da `Classe_Risco_Cod` |
| % Crítico/Alto | Proporção classes >= ALTO |

## Detecção de Cluster Local

Algoritmo simplificado (não DBSCAN):
1. Coleta pontos no buffer 500m
2. Agrupa por `Classe_Risco_Cod`
3. Se contagem >= 5 em classe >= MODERADO → flag `cluster_alert = True`
4. Exibe badge "Cluster de risco detectado" no inspector

## Exportação de Diagnóstico

Botão "Exportar Diagnóstico" no inspector:
- Gera JSON com: ponto central, buffer stats, distribuição, timestamp
- Formato compatível com relatórios técnicos
- Inclui metadados de versão e fonte de dados

## Acessibilidade

- Focus trap no drawer
- `Esc` fecha drawer
- Leitura por screen reader (ARIA live region)
- Contraste AA em todos os elementos
- Navegação por Tab ordenada