# Mapa Interativo

O mapa é o componente central do ASI, oferecendo visualização WebGL de alta performance via Deck.gl.

## Tecnologias

| Camada | Tecnologia | Performance |
|--------|------------|-------------|
| Primária | Deck.gl + MapLibre GL | 60fps WebGL |
| Fallback | Folium + Leaflet.js | Canvas otimizado |

## Camadas Disponíveis

### Pontos TWI (ScatterplotLayer)
- **Geometria**: Círculos proporcionais ao TWI
- **Cor**: Gradiente semântico por classe de risco
- **Interação**: Click para seleção, hover para tooltip
- **Otimização**: Auto-highlight, pickable

### Heatmap (HeatmapLayer)
- **Peso**: TWI normalizado (0-1)
- **Raio**: 30px adaptativo ao zoom
- **Uso**: Visualização de densidade de suscetibilidade

### Hexágonos 3D (HexagonLayer)
- **Raio**: 200m
- **Elevação**: Proporcional à densidade × TWI médio
- **Cobertura**: 90%
- **Uso**: Análise de clusters 3D

### Bairros (GeoJsonLayer)
- **Fonte**: `data/curated/bairros.geojson`
- **Estilo**: Contorno branco 50% opacity, 2px
- **Interação**: Hover highlight, pickable

### Hidrografia (GeoJsonLayer)
- **Fonte**: `data/curated/hidro.geojson`
- **Estilo**: Linha azul (#00BFFF), 2px
- **Interação**: Não pickable (apenas visual)

## Basemaps

| Basemap | Estilo | Fonte |
|---------|--------|-------|
| OSM | Padrão | OpenStreetMap |
| CartoDB Light | Claro | CartoDB |
| CartoDB Dark | Escuro | CartoDB |
| CartoDB Voyager | Híbrido | CartoDB |

## Controles de Navegação

| Ação | Mouse | Teclado |
|------|-------|---------|
| Pan | Drag | Setas |
| Zoom | Scroll | `+` / `-` |
| Rotate | Shift + Drag | — |
| Pitch | Ctrl + Drag | — |
| Reset View | Duplo clique | `R` |

## Seleção Espacial

### Click Simples
Seleciona ponto único, abre inspector lateral com:
- Card de risco colorido
- Buffer 500m (geodésico, GeoPy)
- Gráfico de rosca de risco no buffer
- Métricas estatísticas

### Box Select (Shift + Drag)
Seleciona múltiplos pontos dentro do retângulo:
- Lista de pontos selecionados
- Estatísticas agregadas
- Opção de exportar seleção

## Configuração de Performance

```python
# Em src/sigweb/config.py
MAX_POINTS_DISPLAY = 3000  # Limite para renderização
```

- Amostragem automática se exceder limite
- WebGL instancing para pontos
- Level-of-detail (LOD) por zoom

## Integração Streamlit ↔ React

O componente `AsiMap` (React/Deck.gl) comunica-se via PostMessage:

```javascript
// React → Streamlit
window.sendToStreamlit('click', { lat, lon, twi, classe, bairro })
window.sendToStreamlit('boxSelect', [minLon, minLat, maxLon, maxLat])
window.sendToStreamlit('viewStateChange', viewState)

// Streamlit → React
window.__ASI_MAP_PROPS__ = { data, layers, highlightPoint, ... }
window.__ASI_MAP_RELOAD__()  // Re-render
```

Props injetadas via regex no template HTML no build Python.