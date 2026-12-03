# Interface Principal

A interface do ASI é organizada em três áreas principais:

## 1. Sidebar de Controle (Esquerda)

A sidebar contém todos os controles de interação organizados em expansores:

### Mapa Cartográfico
- **Basemap**: Seleção entre OSM, CartoDB Light, CartoDB Dark, CartoDB Voyager
- **Camadas**: Toggle para pontos TWI, heatmap, hexágonos 3D, bairros, hidrografia, eventos históricos, Defesa Civil
- **Opacity/Zoom**: Controles de transparência e nível de zoom

### Filtros Espaciais
- **Bairro**: Recorte por bairro do Cabo de Santo Agostinho
- **TWI Mínimo**: Slider para limiar inferior de suscetibilidade
- **Janela Temporal**: Range de anos para eventos históricos

### Módulos Analíticos
- **Diagnóstico de Ponto**: Inspector lateral ao clicar no mapa
- **Composição Proporcional**: Gráfico de pizza das classes de risco
- **Distribuição de Frequência**: Histograma do TWI
- **Matriz de Uso do Solo**: Barras empilhadas risco × cobertura
- **Ranking IRA por Bairro**: Índice de Risco Agregado
- **Correlação Cruzada**: TWI × Defesa Civil

### Exportação
- **CSV Filtrado**: Download dos dados filtrados (separador `;`, decimal `,`)

## 2. Mapa Principal (Centro)

Renderização interativa via Deck.gl (WebGL 60fps) ou Folium (fallback):

- **Click**: Seleciona ponto e abre inspector
- **Box Select**: Seleção por retângulo
- **Zoom/Pan**: Navegação padrão
- **Tooltip**: Informações ao hover

## 3. Inspector Lateral (Direita - Condicional)

Aparece ao clicar em um ponto no mapa:

- **Card de Risco**: Classe TWI colorida, coordenadas, bairro
- **Buffer 500m**: Análise geoestatística de vizinhança
- **Gráfico de Rosca**: Distribuição de risco no buffer
- **Métricas**: Média TWI, contagem pontos, classe dominante

## Atalhos de Teclado

| Tecla | Ação |
|-------|------|
| `Esc` | Fecha inspector / drawer |
| `F` | Alterna fullscreen (mapa) |
| `R` | Reset view state |

## Acessibilidade

- Contraste WCAG 2.1 AA (tema dark/light)
- Navegação por teclado completa
- ARIA labels em controles interativos
- Reduced motion respeitado
- Focus visible em todos os elementos

## Responsividade

- **Desktop (≥1280px)**: Sidebar fixa, mapa + inspector lado a lado
- **Tablet (768-1279px)**: Sidebar colapsável, inspector em drawer
- **Mobile (<768px)**: Sidebar bottom sheet, inspector drawer bottom sheet