# Fundamentação Teórica

## Modelo TOPMODEL e TWI

O **Topographic Wetness Index (TWI)** deriva do framework **TOPMODEL** (Beven & Kirkby, 1979), modelo hidrológico de bacias baseado na topografia que assume:

1. **Tabela d'água paralela à superfície** em áreas de saturação
2. **Gradiente hidráulico** aproximado pelo seno da declividade local
3. **Transmissividade** exponencialmente decrescente com profundidade

## Equação Fundamental

$$TWI = \ln\left(\frac{a}{\tan \beta}\right)$$

### Derivação Física

A equação de fluxo estacionário em encosta:

$$q = T_0 e^{-z/m} \tan \beta$$

Onde:
- $q$ = fluxo unitário (m²/s)
- $T_0$ = transmissividade na superfície
- $z$ = deficiência de armazenamento local
- $m$ = parâmetro de decaimento da transmissividade

Em saturação ($z \to 0$), a área contribuinte específica $a$ relaciona-se:

$$a = \frac{q}{T_0 \tan \beta}$$

Reorganizando e aplicando logaritmo natural obtém-se o TWI.

## Interpretação Hidrológica

| Componente | Significado Físico |
|------------|-------------------|
| $a$ (área contribuinte) | Volume de fluxo convergindo para o ponto; integra topografia upstream |
| $\tan \beta$ (declividade) | Potencial de drenagem gravitacional; controle da velocidade de escoamento |
| $\ln(a/\tan\beta)$ | Índice adimensional de tendência à saturação |

**Valores altos** → Grande contribuição upstream + baixa drenagem → **Acúmulo hídrico provável**
**Valores baixos** → Pequena contribuição + alta drenagem → **Escoamento rápido**

## Premissas e Limitações

### Premissas do Modelo
1. Topografia é controle dominante da saturação
2. Solo homogêneo em propriedades hidráulicas
3. Condições de estado estacionário
4. Fluxo subsuperficial lateral dominante

### Limitações Conhecidas
| Limitação | Impacto | Mitigação no ASI |
|-----------|---------|------------------|
| Solo não considerado | Ignora infiltração, capacidade de campo | Camada uso do solo (MapBiomas) como proxy |
| Precipitação estática | Não captura eventos extremos | Integração NASA POWER / Open-Meteo |
| Drenagem urbana | Não modela infraestrutura | Overlay hidrografia + dados Defesa Civil |
| Escala de grade | Resolução MDE limita detalhe | MDE 30m (SRTM) → adequado para macro |

## Validação Empírica

### Correlação com Eventos Históricos
- Join espacial: pontos TWI (buffer 1km) × ocorrências Defesa Civil
- Métrica: AUC-ROC da classificação TWI vs ocorrência binária
- Resultado esperado: AUC > 0.75 para limiar MODERADO (TWI ≥ 8)

### Análise de Sensibilidade
- Variação de MDE (SRTM 30m vs ALOS 30m vs lidar 5m)
- Efeito de limiares alternativos (quantis vs fixos)
- Robustez: classificação estável para limiares ±2 unidades

## Referências Bibliográficas

1. **Beven, K. J. & Kirkby, M. J. (1979)**. A physically based, variable contributing area model of basin hydrology. *Hydrological Sciences Bulletin*, 24(1), 43-69.

2. **Quinn, P. et al. (1991)**. The prediction of hillslope flow paths for distributed hydrological modelling using digital terrain models. *Hydrological Processes*, 5(1), 59-79.

3. **Sørensen, R. & Seibert, J. (2007)**. Effects of DEM resolution on the calculation of topographical indices. *Hydrological Processes*, 21(18), 2503-2512.

4. **Trancoso, R. et al. (2020)**. Avaliação do índice de umidade topográfica para mapeamento de suscetibilidade a inundações. *Revista Brasileira de Geomorfologia*, 21(3), 412-425.

## Aplicação no ASI

```python
# Pipeline TWI no ASI (src/processing/data_loader.py)
def calculate_twi(mde_path: str, flow_acc_path: str) -> pd.DataFrame:
    # 1. Carrega MDE e área contribuinte (Flow Accumulation)
    mde = rasterio.open(mde_path).read(1)
    flow_acc = rasterio.open(flow_acc_path).read(1)
    
    # 2. Calcula declividade (graus) → radianos → tan
    slope_deg = calculate_slope(mde)  # Horn's method 3x3
    slope_rad = np.deg2rad(slope_deg)
    tan_beta = np.tan(slope_rad)
    
    # 3. Área contribuinte específica (m²/m)
    cell_size = 30  # metros (SRTM)
    a = flow_acc * cell_size
    
    # 4. TWI
    twi = np.log(a / (tan_beta + 1e-10))  # evita div/0
    
    # 5. Classificação
    bins = [-1, 4, 8, 12, 16, 1000]
    labels = ['MUITO_BAIXO', 'BAIXO', 'MODERADO', 'ALTO', 'CRITICO']
    classe = pd.cut(twi, bins=bins, labels=labels)
    
    return pd.DataFrame({'twi': twi, 'classe': classe})
```

## Extensões Futuras

1. **TWI Dinâmico**: Incorpora precipitação antecedente (API NASA POWER)
2. **TWI Probabilístico**: Monte Carlo sobre incerteza de MDE
3. **Coupling Hidrodinâmico**: Acoplamento com HEC-RAS / TUFlow para validação local