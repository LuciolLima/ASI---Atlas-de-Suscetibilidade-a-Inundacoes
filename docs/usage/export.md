# Exportação de Dados

## CSV Filtrado

A exportação gera CSV com os dados atualmente filtrados na visualização.

### Formato

| Parâmetro | Valor |
|-----------|-------|
| Separador | `;` (ponto e vírgula) |
| Decimal | `,` (vírgula) |
| Encoding | UTF-8 |
| BOM | Sim (UTF-8-SIG para Excel BR) |
| Header | Incluído |

### Colunas Exportadas

| Coluna | Tipo | Descrição |
|--------|------|-----------|
| `latitude` | float64 | Latitude WGS84 |
| `longitude` | float64 | Longitude WGS84 |
| `twi` | float64 | Topographic Wetness Index |
| `classe_risco_cod` | string | CRITICO/ALTO/MODERADO/BAIXO/MUITO_BAIXO |
| `classe_risco_label` | string | Rótulo legível |
| `bairro` | string | Nome do bairro (se aplicável) |
| `uso_solo_cod` | int | Código MapBiomas |
| `uso_solo_desc` | string | Descrição uso do solo |
| `ibge_situacao` | int | Código situação IBGE |
| `ibge_situacao_desc` | string | Descrição situação |

### Filtros Aplicados

O CSV reflete **exatamente** o estado atual:
- Bairro selecionado
- TWI mínimo
- Janela temporal (eventos)
- Camadas ativas (pontos visíveis)

### Implementação

```python
def export_filtered_csv(df: pd.DataFrame, filename: str = "asi_export") -> bytes:
    """Gera CSV formatado para BR."""
    # Aplica formatação decimal
    df_fmt = df.copy()
    float_cols = df_fmt.select_dtypes(include=['float64']).columns
    for col in float_cols:
        df_fmt[col] = df_fmt[col].apply(lambda x: f"{x:.4f}".replace('.', ','))
    
    # Gera CSV
    csv_str = df_fmt.to_csv(
        sep=';',
        index=False,
        encoding='utf-8-sig',
        decimal=',',  # pandas 2.0+
    )
    return csv_str.encode('utf-8-sig')
```

### Download no Streamlit

```python
csv_bytes = export_filtered_csv(filtered_df)
st.download_button(
    "📥 Baixar CSV Filtrado",
    data=csv_bytes,
    file_name=f"asi_export_{datetime.now():%Y%m%d_%H%M}.csv",
    mime="text/csv",
)
```

## Exportação de Gráficos

### PNG (Alta Resolução)
```python
img_bytes = fig.to_image(format="png", width=1920, height=1080, scale=2)
st.download_button("📥 PNG", data=img_bytes, file_name="chart.png", mime="image/png")
```

### HTML Standalone
```python
html_str = fig.to_html(include_plotlyjs="cdn", full_html=True)
st.download_button("📥 HTML", data=html_str, file_name="chart.html", mime="text/html")
```

## Exportação de Relatório (PDF)

Gera relatório técnico completo via `report_generator.py`:

- Capa com metadados
- Sumário executivo
- Metodologia (TWI, limiares)
- Mapas (basemap + camadas ativas)
- Dashboards (todos os gráficos)
- Diagnóstico de pontos selecionados
- Referências bibliográficas
- Apêndices (dados brutos, logs)

**Dependência**: `weasyprint` + fonts system (não incluído por default)

## Metadados de Exportação

Todo arquivo exportado inclui header comentado:

```csv
# ASI Atlas de Suscetibilidade a Inundacoes v3.1
# Exportado em: 2024-01-15 14:30:00 UTC
# Filtros: bairro=Centro; twi_min=8.0; time_range=2010-2024
# Fonte: data_V3.0 (SHA256: a1b2c3d4...)
# Licenca: Apache 2.0 + Termos de Uso
```