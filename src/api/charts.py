"""SISTEMA ASI — VISUALIZAÇÕES PARA APIs EXTERNAS
Versão: 1.0 — Gráficos Plotly profissionais para Open-Meteo, NASA POWER, IBGE SIDRA
"""

from __future__ import annotations

from typing import Any

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots

from src.core.error_boundary import analytics_error_boundary

# ════════════════════════════════════════════════════════════════════════════════
# PALETA DE CORES ASI
# ════════════════════════════════════════════════════════════════════════════════

ASI_COLORS = {
    'primary': '#2E86C1',
    'secondary': '#00B4D8',
    'critical': '#8B0000',
    'high': '#FF4500',
    'moderate': '#FFD700',
    'low': '#1E90FF',
    'very_low': '#ADD8E6',
    'background': '#080C10',
    'surface': '#0D1219',
    'border': '#1C2A38',
    'border_hi': '#2E4A64',
    'text': '#C8D6E0',
    'text_dim': '#5A7A8A',
    'success': '#2ECC71',
    'warning': '#F39C12',
}

# Sequências de cores para gráficos categóricos
RISK_COLOR_SEQ = ['#8B0000', '#FF4500', '#FFD700', '#1E90FF', '#ADD8E6']
API_COLOR_SEQ = ['#2E86C1', '#00B4D8', '#E74C3C', '#F39C12', '#2ECC71', '#9B59B6']


# ════════════════════════════════════════════════════════════════════════════════
# LAYOUT BASE PARA GRÁFICOS
# ════════════════════════════════════════════════════════════════════════════════

def get_asi_layout(title: str = "", height: int = 400, **kwargs) -> dict[str, Any]:
    """Retorna layout padrão ASI para gráficos Plotly."""
    layout = {
        'title': {
            'text': title,
            'font': {'family': 'IBM Plex Sans', 'size': 14, 'color': ASI_COLORS['text']},
            'x': 0.02,
        },
        'paper_bgcolor': ASI_COLORS['background'],
        'plot_bgcolor': ASI_COLORS['surface'],
        'font': {'family': 'IBM Plex Sans', 'color': ASI_COLORS['text'], 'size': 11},
        'height': height,
        'margin': {'l': 60, 'r': 30, 't': 50, 'b': 50},
        'xaxis': {
            'gridcolor': ASI_COLORS['border'],
            'zerolinecolor': ASI_COLORS['border'],
            'linecolor': ASI_COLORS['border_hi'],
            'title_font': {'family': 'IBM Plex Mono', 'size': 11, 'color': ASI_COLORS['text_dim']},
            'tickfont': {'family': 'IBM Plex Mono', 'size': 10, 'color': ASI_COLORS['text_dim']},
        },
        'yaxis': {
            'gridcolor': ASI_COLORS['border'],
            'zerolinecolor': ASI_COLORS['border'],
            'linecolor': ASI_COLORS['border_hi'],
            'title_font': {'family': 'IBM Plex Mono', 'size': 11, 'color': ASI_COLORS['text_dim']},
            'tickfont': {'family': 'IBM Plex Mono', 'size': 10, 'color': ASI_COLORS['text_dim']},
        },
        'legend': {
            'bgcolor': 'rgba(13,18,25,0.8)',
            'bordercolor': ASI_COLORS['border'],
            'borderwidth': 1,
            'font': {'family': 'IBM Plex Sans', 'size': 10, 'color': ASI_COLORS['text']},
            'orientation': 'h',
            'yanchor': 'bottom',
            'y': -0.15,
            'xanchor': 'center',
            'x': 0.5,
        },
        'hovermode': 'x unified',
        'hoverlabel': {
            'bgcolor': ASI_COLORS['surface'],
            'bordercolor': ASI_COLORS['border'],
            'font': {'family': 'IBM Plex Sans', 'size': 11},
        },
    }
    layout.update(kwargs)
    return layout


def apply_asi_style(fig: go.Figure, title: str = "", height: int = 400) -> go.Figure:
    """Aplica estilo ASI a uma figura existente."""
    fig.update_layout(get_asi_layout(title, height))
    return fig


# ════════════════════════════════════════════════════════════════════════════════
# GRÁFICOS OPEN-METEO
# ════════════════════════════════════════════════════════════════════════════════

def plot_open_meteo_precipitation(df: pd.DataFrame, station: str = "ESTAÇÃO",
                                   forecast_df: pd.DataFrame | None = None) -> go.Figure:
    """Gráfico de precipitação histórica + previsão."""
    fig = go.Figure()

    # Histórico - barras
    if not df.empty and 'precipitacao_mm' in df.columns:
        fig.add_trace(go.Bar(
            x=df['data'],
            y=df['precipitacao_mm'],
            name='Precipitação (Histórico)',
            marker_color='rgba(46, 134, 193, 0.6)',
            marker_line=dict(color=ASI_COLORS['primary'], width=0.5),
            hovertemplate='%{x|%d/%m/%Y %H:%M}<br>Precipitação: %{y:.1f} mm<extra></extra>',
        ))

    # Previsão - linha + área
    if forecast_df is not None and not forecast_df.empty and 'precipitacao_mm' in forecast_df.columns:
        fig.add_trace(go.Scatter(
            x=forecast_df['data'],
            y=forecast_df['precipitacao_mm'],
            mode='lines+markers',
            name='Previsão',
            line=dict(color=ASI_COLORS['warning'], width=2, dash='dot'),
            marker=dict(size=5, color=ASI_COLORS['warning']),
            fill='tozeroy',
            fillcolor='rgba(243, 156, 18, 0.15)',
            hovertemplate='%{x|%d/%m/%Y %H:%M}<br>Previsto: %{y:.1f} mm<extra></extra>',
        ))

        # Probabilidade de precipitação se disponível
        if 'probabilidade_precipitacao_pct' in forecast_df.columns:
            fig.add_trace(go.Scatter(
                x=forecast_df['data'],
                y=forecast_df['probabilidade_precipitacao_pct'],
                mode='lines',
                name='Prob. Precip. (%)',
                line=dict(color='rgba(243, 156, 18, 0.5)', width=1, dash='dash'),
                yaxis='y2',
                hovertemplate='%{x|%d/%m/%Y %H:%M}<br>Prob: %{y:.0f}%<extra></extra>',
            ))

    fig.update_layout(
        get_asi_layout(
            f"🌧️ Precipitação — {station}",
            height=450,
            yaxis_title="Precipitação (mm)",
            yaxis2=dict(
                title="Probabilidade (%)",
                overlaying='y',
                side='right',
                range=[0, 100],
                showgrid=False,
                tickfont=dict(family='IBM Plex Mono', size=10, color=ASI_COLORS['text_dim']),
                title_font=dict(family='IBM Plex Mono', size=11, color=ASI_COLORS['text_dim']),
            ),
        )
    )
    return fig


def plot_open_meteo_temperature(df: pd.DataFrame, station: str = "ESTAÇÃO",
                                 forecast_df: pd.DataFrame | None = None) -> go.Figure:
    """Gráfico de temperatura (min/max/média) com banda de variação."""
    fig = go.Figure()

    # Histórico
    if not df.empty:
        if 'temperatura_2m_max' in df.columns and 'temperatura_2m_min' in df.columns:
            # Banda min-max
            fig.add_trace(go.Scatter(
                x=pd.concat([df['data'], df['data'][::-1]]),
                y=pd.concat([df['temperatura_2m_max'], df['temperatura_2m_min'][::-1]]),
                fill='toself',
                fillcolor='rgba(46, 134, 193, 0.15)',
                line=dict(color='rgba(255,255,255,0)'),
                name='Faixa Min-Max (Histórico)',
                hoverinfo='skip',
                showlegend=True,
            ))

        if 'temperatura_2m_max' in df.columns:
            fig.add_trace(go.Scatter(
                x=df['data'], y=df['temperatura_2m_max'],
                mode='lines', name='Máxima (Histórico)',
                line=dict(color=ASI_COLORS['high'], width=1.5),
                hovertemplate='%{x|%d/%m/%Y}<br>Máx: %{y:.1f}°C<extra></extra>',
            ))
        if 'temperatura_2m_min' in df.columns:
            fig.add_trace(go.Scatter(
                x=df['data'], y=df['temperatura_2m_min'],
                mode='lines', name='Mínima (Histórico)',
                line=dict(color=ASI_COLORS['low'], width=1.5),
                hovertemplate='%{x|%d/%m/%Y}<br>Mín: %{y:.1f}°C<extra></extra>',
            ))
        if 'temperatura_2m' in df.columns:
            fig.add_trace(go.Scatter(
                x=df['data'], y=df['temperatura_2m'],
                mode='lines', name='Média (Histórico)',
                line=dict(color=ASI_COLORS['primary'], width=2),
                hovertemplate='%{x|%d/%m/%Y}<br>Média: %{y:.1f}°C<extra></extra>',
            ))

    # Previsão
    if forecast_df is not None and not forecast_df.empty:
        if 'temperatura_2m_max' in forecast_df.columns and 'temperatura_2m_min' in forecast_df.columns:
            fig.add_trace(go.Scatter(
                x=pd.concat([forecast_df['data'], forecast_df['data'][::-1]]),
                y=pd.concat([forecast_df['temperatura_2m_max'], forecast_df['temperatura_2m_min'][::-1]]),
                fill='toself',
                fillcolor='rgba(243, 156, 18, 0.1)',
                line=dict(color='rgba(255,255,255,0)'),
                name='Faixa Min-Max (Previsão)',
                hoverinfo='skip',
                showlegend=True,
            ))
        if 'temperatura_2m_max' in forecast_df.columns:
            fig.add_trace(go.Scatter(
                x=forecast_df['data'], y=forecast_df['temperatura_2m_max'],
                mode='lines+markers', name='Máxima (Previsão)',
                line=dict(color=ASI_COLORS['high'], width=2, dash='dot'),
                marker=dict(size=4, symbol='diamond'),
                hovertemplate='%{x|%d/%m/%Y}<br>Máx Prevista: %{y:.1f}°C<extra></extra>',
            ))
        if 'temperatura_2m_min' in forecast_df.columns:
            fig.add_trace(go.Scatter(
                x=forecast_df['data'], y=forecast_df['temperatura_2m_min'],
                mode='lines+markers', name='Mínima (Previsão)',
                line=dict(color=ASI_COLORS['low'], width=2, dash='dot'),
                marker=dict(size=4, symbol='diamond'),
                hovertemplate='%{x|%d/%m/%Y}<br>Mín Prevista: %{y:.1f}°C<extra></extra>',
            ))

    fig.update_layout(
        get_asi_layout(
            f"🌡️ Temperatura — {station}",
            height=400,
            yaxis_title="Temperatura (°C)",
        )
    )
    return fig


def plot_open_meteo_multi_station(df: pd.DataFrame) -> go.Figure:
    """Gráfico comparativo multi-estação (precipitação acumulada + temperatura média)."""
    if df.empty or 'estacao' not in df.columns:
        return go.Figure()

    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=('Precipitação Total por Estação', 'Temperatura Média por Estação'),
        vertical_spacing=0.12,
        specs=[[{"type": "bar"}], [{"type": "box"}]],
    )

    stations = sorted(df['estacao'].unique())
    colors = API_COLOR_SEQ[:len(stations)]

    # Precipitação total por estação
    precip_totals = df.groupby('estacao')['precipitacao_mm'].sum().reset_index()
    for i, station in enumerate(stations):
        station_data = precip_totals[precip_totals['estacao'] == station]
        if not station_data.empty:
            fig.add_trace(go.Bar(
                x=[station_data['estacao'].iloc[0]],
                y=[station_data['precipitacao_mm'].iloc[0]],
                name=station,
                marker_color=colors[i % len(colors)],
                showlegend=True,
                hovertemplate=f'{station}<br>Total: %{{y:.1f}} mm<extra></extra>',
            ), row=1, col=1)

    # Box plot de temperatura por estação
    if 'temperatura_2m_max' in df.columns:
        for i, station in enumerate(stations):
            station_df = df[df['estacao'] == station]
            if not station_df.empty and 'temperatura_2m_max' in station_df.columns:
                fig.add_trace(go.Box(
                    y=station_df['temperatura_2m_max'],
                    name=station,
                    marker_color=colors[i % len(colors)],
                    showlegend=False,
                    boxpoints='outliers',
                    hovertemplate=f'{station}<br>Temp: %{{y:.1f}}°C<extra></extra>',
                ), row=2, col=1)

    fig.update_layout(
        get_asi_layout("📊 Comparativo Multi-Estações", height=550),
        barmode='group',
        showlegend=True,
    )
    fig.update_xaxes(title_text="", row=1, col=1)
    fig.update_yaxes(title_text="Precipitação Total (mm)", row=1, col=1)
    fig.update_yaxes(title_text="Temp. Máxima (°C)", row=2, col=1)
    return fig


# ════════════════════════════════════════════════════════════════════════════════
# GRÁFICOS NASA POWER
# ════════════════════════════════════════════════════════════════════════════════

def plot_nasa_power_overview(df: pd.DataFrame, station: str = "ESTAÇÃO") -> go.Figure:
    """Dashboard 2x2 com os principais indicadores NASA POWER."""
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=(
            '☀️ Radiação Solar (GHI / Céu Limpo)',
            '💧 Umidade do Solo (3 Camadas)',
            '🌡️ Temperatura (Máx / Mín / Média)',
            '🌧️ Precipitação vs Evapotranspiração'
        ),
        vertical_spacing=0.1,
        horizontal_spacing=0.08,
    )

    # 1. Radiação Solar
    if 'rad_solar_todo_céu_kwh_m2_dia' in df.columns:
        fig.add_trace(go.Scatter(
            x=df['data'], y=df['rad_solar_todo_céu_kwh_m2_dia'],
            mode='lines', name='GHI (Todo Céu)',
            line=dict(color=ASI_COLORS['warning'], width=1.5),
            fill='tozeroy', fillcolor='rgba(243, 156, 18, 0.1)',
        ), row=1, col=1)
    if 'rad_solar_céu_limpo_kwh_m2_dia' in df.columns:
        fig.add_trace(go.Scatter(
            x=df['data'], y=df['rad_solar_céu_limpo_kwh_m2_dia'],
            mode='lines', name='Céu Limpo',
            line=dict(color=ASI_COLORS['primary'], width=1, dash='dot'),
        ), row=1, col=1)

    # 2. Umidade do Solo (3 camadas)
    soil_cols = {
        'umidade_solo_superficial': ('0-5 cm', ASI_COLORS['critical']),
        'umidade_solo_radicular': ('0-100 cm', ASI_COLORS['high']),
        'umidade_solo_perfil': ('Perfil Total', ASI_COLORS['moderate']),
    }
    for col, (label, color) in soil_cols.items():
        if col in df.columns:
            fig.add_trace(go.Scatter(
                x=df['data'], y=df[col],
                mode='lines', name=f'Umidade {label}',
                line=dict(color=color, width=1.5),
            ), row=1, col=2)
    # Linha de saturação crítica
    fig.add_hline(y=0.85, line_dash="dash", line_color=ASI_COLORS['critical'],
                  line_width=1, annotation_text="Saturação Crítica (0.85)",
                  row=1, col=2)

    # 3. Temperatura
    temp_cols = {
        't2m_max': ('Máxima', ASI_COLORS['high']),
        't2m_media': ('Média', ASI_COLORS['primary']),
        't2m_min': ('Mínima', ASI_COLORS['low']),
    }
    for col, (label, color) in temp_cols.items():
        if col in df.columns:
            fig.add_trace(go.Scatter(
                x=df['data'], y=df[col],
                mode='lines', name=f'T {label}',
                line=dict(color=color, width=1.5),
            ), row=2, col=1)

    # 4. Precipitação vs ET0
    if 'precipitacao_mm' in df.columns:
        fig.add_trace(go.Bar(
            x=df['data'], y=df['precipitacao_mm'],
            name='Precipitação (P)',
            marker_color='rgba(46, 134, 193, 0.6)',
        ), row=2, col=2)
    if 'et0_fao_evapotranspiracao_mm' in df.columns:
        fig.add_trace(go.Scatter(
            x=df['data'], y=df['et0_fao_evapotranspiracao_mm'],
            mode='lines+markers', name='ET₀',
            line=dict(color=ASI_COLORS['warning'], width=2, dash='dot'),
            marker=dict(size=3),
        ), row=2, col=2)

    fig.update_layout(
        get_asi_layout(f"🛰️ NASA POWER — {station}", height=600),
        barmode='overlay',
    )
    fig.update_yaxes(title_text="Radiação (kWh/m²/dia)", row=1, col=1)
    fig.update_yaxes(title_text="Umidade (0-1)", row=1, col=2)
    fig.update_yaxes(title_text="Temperatura (°C)", row=2, col=1)
    fig.update_yaxes(title_text="mm/dia", row=2, col=2)
    return fig


def plot_nasa_power_soil_moisture(df: pd.DataFrame, station: str = "ESTAÇÃO") -> go.Figure:
    """Gráfico dedicado à umidade do solo com zonas de risco."""
    fig = go.Figure()

    # Zonas de risco como background
    fig.add_hrect(y0=0.85, y1=1.0, fillcolor=ASI_COLORS['critical'], opacity=0.1,
                  annotation_text="CRÍTICO (>0.85)", annotation_position="left")
    fig.add_hrect(y0=0.70, y1=0.85, fillcolor=ASI_COLORS['high'], opacity=0.1,
                  annotation_text="ATENÇÃO (0.70-0.85)", annotation_position="left")
    fig.add_hrect(y0=0.30, y1=0.70, fillcolor=ASI_COLORS['moderate'], opacity=0.05,
                  annotation_text="NORMAL (0.30-0.70)", annotation_position="left")
    fig.add_hrect(y0=0, y1=0.30, fillcolor=ASI_COLORS['low'], opacity=0.1,
                  annotation_text="SECO (<0.30)", annotation_position="left")

    soil_cols = {
        'umidade_solo_superficial': ('Superficial (0-5 cm)', ASI_COLORS['critical']),
        'umidade_solo_radicular': ('Radicular (0-100 cm)', ASI_COLORS['high']),
        'umidade_solo_perfil': ('Perfil Total', ASI_COLORS['moderate']),
    }

    for col, (label, color) in soil_cols.items():
        if col in df.columns:
            fig.add_trace(go.Scatter(
                x=df['data'], y=df[col],
                mode='lines', name=label,
                line=dict(color=color, width=2),
                hovertemplate=f'{label}<br>%{{x|%d/%m/%Y}}<br>Umidade: %{{y:.2f}}<extra></extra>',
            ))

    # Média móvel 7 dias para tendência
    if 'umidade_solo_superficial' in df.columns:
        df_smooth = df.copy()
        df_smooth['ma7'] = df_smooth['umidade_solo_superficial'].rolling(7, center=True).mean()
        fig.add_trace(go.Scatter(
            x=df_smooth['data'], y=df_smooth['ma7'],
            mode='lines', name='Média Móvel 7d (Superficial)',
            line=dict(color=ASI_COLORS['secondary'], width=2, dash='dash'),
            hovertemplate='MM7 Superficial<br>%{x|%d/%m/%Y}: %{y:.2f}<extra></extra>',
        ))

    fig.update_layout(
        get_asi_layout(f"💧 Umidade do Solo (NASA POWER) — {station}", height=400,
                       yaxis_title="Umidade Volumétrica (0-1)",
                       yaxis=dict(range=[0, 1.05])),
    )
    return fig


def plot_nasa_power_water_balance(df: pd.DataFrame, station: str = "ESTAÇÃO") -> go.Figure:
    """Balanço hídrico: P - ET₀ - ΔUmidade."""
    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=('Balanço Hídrico Diário (P - ET₀)', 'Déficit/Excedente Acumulado'),
        vertical_spacing=0.12,
        row_heights=[0.6, 0.4],
    )

    if not all(c in df.columns for c in ['precipitacao_mm', 'et0_fao_evapotranspiracao_mm']):
        return fig

    # Balanço diário
    balance = df['precipitacao_mm'] - df['et0_fao_evapotranspiracao_mm']

    # Barras coloridas por sinal
    colors = [ASI_COLORS['success'] if b >= 0 else ASI_COLORS['critical'] for b in balance]

    fig.add_trace(go.Bar(
        x=df['data'], y=balance,
        name='Balanço (P - ET₀)',
        marker_color=colors,
        hovertemplate='%{x|%d/%m/%Y}<br>Balanço: %{y:.1f} mm<extra></extra>',
    ), row=1, col=1)

    # Linha zero
    fig.add_hline(y=0, line_dash="dash", line_color=ASI_COLORS['text_dim'], row=1, col=1)

    # Linhas de P e ET0
    fig.add_trace(go.Scatter(
        x=df['data'], y=df['precipitacao_mm'],
        mode='lines', name='Precipitação (P)',
        line=dict(color=ASI_COLORS['primary'], width=1.5),
    ), row=1, col=1)
    fig.add_trace(go.Scatter(
        x=df['data'], y=df['et0_fao_evapotranspiracao_mm'],
        mode='lines', name='ET₀',
        line=dict(color=ASI_COLORS['warning'], width=1.5, dash='dot'),
    ), row=1, col=1)

    # Acumulado
    cumulative = balance.cumsum()
    colors_cum = [ASI_COLORS['success'] if c >= 0 else ASI_COLORS['critical'] for c in cumulative]
    fig.add_trace(go.Bar(
        x=df['data'], y=cumulative,
        name='Acumulado',
        marker_color=colors_cum,
        hovertemplate='%{x|%d/%m/%Y}<br>Acumulado: %{y:.1f} mm<extra></extra>',
    ), row=2, col=1)
    fig.add_hline(y=0, line_dash="dash", line_color=ASI_COLORS['text_dim'], row=2, col=1)

    fig.update_layout(
        get_asi_layout(f"⚖️ Balanço Hídrico (NASA POWER) — {station}", height=500),
        barmode='overlay',
    )
    fig.update_yaxes(title_text="Balanço Diário (mm)", row=1, col=1)
    fig.update_yaxes(title_text="Acumulado (mm)", row=2, col=1)
    return fig


# ════════════════════════════════════════════════════════════════════════════════
# GRÁFICOS IBGE SIDRA
# ════════════════════════════════════════════════════════════════════════════════

def plot_ibge_sidra_population(df: pd.DataFrame) -> go.Figure:
    """Gráfico de população por município (top 15)."""
    if df.empty or 'populacao_total' not in df.columns:
        return go.Figure()

    df_top = df.nlargest(15, 'populacao_total').sort_values('populacao_total')

    fig = go.Figure(go.Bar(
        x=df_top['populacao_total'] / 1000,
        y=df_top['municipio'],
        orientation='h',
        marker_color=ASI_COLORS['primary'],
        hovertemplate='%{y}<br>População: %{x:,.0f} mil<extra></extra>',
    ))

    fig.update_layout(
        get_asi_layout("👥 Top 15 Municípios — População (Censo 2022)", height=500),
        xaxis_title="População (mil habitantes)",
        yaxis={'categoryorder': 'total ascending'},
    )
    return fig


def plot_ibge_sidra_sanitation(df: pd.DataFrame) -> go.Figure:
    """Gráfico de saneamento adequado (%) - scatter population vs saneamento."""
    if df.empty or 'perc_saneamento_adequado' not in df.columns:
        return go.Figure()

    fig = go.Figure()

    # Colorir por classe de vulnerabilidade se disponível
    if 'classe_vulnerabilidade' in df.columns:
        color_map = {
            'CRITICA': ASI_COLORS['critical'],
            'ALTA': ASI_COLORS['high'],
            'MODERADA': ASI_COLORS['moderate'],
            'BAIXA': ASI_COLORS['low'],
            'SEM DADOS': ASI_COLORS['text_dim'],
        }
        colors = df['classe_vulnerabilidade'].map(color_map).fillna(ASI_COLORS['text_dim'])
    else:
        colors = ASI_COLORS['primary']

    fig.add_trace(go.Scatter(
        x=df['populacao_total'] / 1000,
        y=df['perc_saneamento_adequado'],
        mode='markers',
        marker=dict(
            size=12,
            color=colors,
            line=dict(width=1, color='rgba(255,255,255,0.3)'),
            opacity=0.8,
        ),
        text=df['municipio'],
        hovertemplate='<b>%{text}</b><br>Pop: %{x:,.0f} mil<br>Saneamento: %{y:.1f}%<extra></extra>',
    ))

    # Linha de referência 80%
    fig.add_hline(y=80, line_dash="dash", line_color=ASI_COLORS['success'],
                  annotation_text="Meta Saneamento Adequado (80%)", annotation_position="left")

    fig.update_layout(
        get_asi_layout("🚿 Saneamento vs População (IBGE SIDRA)", height=500),
        xaxis_title="População (mil hab)",
        yaxis_title="% Saneamento Adequado",
        yaxis=dict(range=[0, 105]),
    )
    return fig


def plot_ibge_sidra_vulnerability(df: pd.DataFrame) -> go.Figure:
    """Gráfico de vulnerabilidade por município."""
    if df.empty or 'classe_vulnerabilidade' not in df.columns:
        return go.Figure()

    order = ['CRITICA', 'ALTA', 'MODERADA', 'BAIXA', 'SEM DADOS']
    df['classe_vulnerabilidade'] = pd.Categorical(df['classe_vulnerabilidade'], categories=order, ordered=True)
    df_sorted = df.sort_values('classe_vulnerabilidade')

    color_map = {
        'CRITICA': ASI_COLORS['critical'],
        'ALTA': ASI_COLORS['high'],
        'MODERADA': ASI_COLORS['moderate'],
        'BAIXA': ASI_COLORS['low'],
        'SEM DADOS': ASI_COLORS['text_dim'],
    }

    fig = go.Figure(go.Bar(
        y=df_sorted['municipio'],
        x=df_sorted['perc_vulnerabilidade'],
        orientation='h',
        marker_color=[color_map[c] for c in df_sorted['classe_vulnerabilidade']],
        hovertemplate='<b>%{y}</b><br>Vulnerabilidade: %{x:.1f}%<extra></extra>',
    ))

    fig.update_layout(
        get_asi_layout("⚠️ Vulnerabilidade Social por Município (IBGE SIDRA)", height=600),
        xaxis_title="Índice de Vulnerabilidade (%)",
        xaxis=dict(range=[0, 105]),
    )
    return fig


# ════════════════════════════════════════════════════════════════════════════════
# RENDERIZADOR DO API HUB
# ════════════════════════════════════════════════════════════════════════════════

def render_api_hub_dashboard() -> None:
    """Renderiza o dashboard completo do Hub de Dados Externos."""
    st.markdown("## 🌐 Hub de Dados Externos — Visualizações")

    # Tabs para cada API
    tab1, tab2, tab3, tab4 = st.tabs([
        "🌤️ Open-Meteo",
        "🛰️ NASA POWER",
        "📊 IBGE SIDRA",
        "🔄 Comparativo"
    ])

    with tab1:
        _render_open_meteo_tab()

    with tab2:
        _render_nasa_power_tab()

    with tab3:
        _render_ibge_sidra_tab()

    with tab4:
        _render_comparativo_tab()


@analytics_error_boundary("Erro ao carregar Open-Meteo")
def _render_open_meteo_tab() -> None:
    from src.api.open_meteo import (
        fetch_multi_estacoes_pe_cached,
        fetch_precipitacao_forecast_cached,
        fetch_precipitacao_pe_cached,
    )
    from src.api.ibge_sidra import get_pe_municipios_coordenadas

    # Lista dinâmica dos 185 municípios de PE
    municipios_pe = sorted(get_pe_municipios_coordenadas().keys())

    col1, col2 = st.columns([2, 1])
    with col1:
        station = st.selectbox(
            "Município",
            municipios_pe,
            index=municipios_pe.index("RECIFE") if "RECIFE" in municipios_pe else 0,
            key="om_station",
            help="Selecione qualquer um dos 185 municípios de Pernambuco"
        )
    with col2:
        days_back = st.slider("Dias históricos", 7, 90, 30, key="om_days")

    # Carrega dados
    with st.spinner("Carregando Open-Meteo..."):
        hist = fetch_precipitacao_pe_cached(station, days_back)
        forecast = fetch_precipitacao_forecast_cached(station, 7)
        multi = fetch_multi_estacoes_pe_cached(days_back=days_back)

    # Gráfico Precipitação
    if hist.success and hist.data is not None:
        fig = plot_open_meteo_precipitation(hist.data, station,
                                            forecast.data if forecast.success else None)
        st.plotly_chart(fig, use_container_width=True)

    # Temperatura
    col1, col2 = st.columns(2)
    with col1:
        if hist.success and hist.data is not None:
            fig_temp = plot_open_meteo_temperature(hist.data, station,
                                                   forecast.data if forecast.success else None)
            st.plotly_chart(fig_temp, use_container_width=True)

    with col2:
        if multi.success and multi.data is not None:
            fig_multi = plot_open_meteo_multi_station(multi.data)
            st.plotly_chart(fig_multi, use_container_width=True)

    # Métricas rápidas
    if hist.success and hist.data is not None:
        df = hist.data
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("📍 Município", station)
        col2.metric("🌧️ Precip Total", f"{df['precipitacao_mm'].sum():.1f} mm")
        col3.metric("🌡️ Temp Média", f"{df.get('temperatura_2m_media', pd.Series([0])).mean():.1f}°C")
        col4.metric("📊 Registros", len(df))


@analytics_error_boundary("Erro ao carregar NASA POWER")
def _render_nasa_power_tab() -> None:
    from src.api.nasa_power import (
        fetch_nasa_power_historico_cached,
        fetch_nasa_power_pe_cached,
    )
    from src.api.ibge_sidra import get_pe_municipios_coordenadas

    # Lista dinâmica dos 185 municípios de PE
    municipios_pe = sorted(get_pe_municipios_coordenadas().keys())

    col1, col2 = st.columns([2, 1])
    with col1:
        station = st.selectbox(
            "Município",
            municipios_pe,
            index=municipios_pe.index("RECIFE") if "RECIFE" in municipios_pe else 0,
            key="np_station",
            help="Selecione qualquer um dos 185 municípios de Pernambuco"
        )
    with col2:
        years = st.slider("Anos de histórico", 1, 10, 2, key="np_years")

    with st.spinner("Carregando NASA POWER..."):
        recent = fetch_nasa_power_pe_cached(station, 30)
        historico = fetch_nasa_power_historico_cached(station, years)

    # Overview 2x2
    if recent.success and recent.data is not None:
        fig_overview = plot_nasa_power_overview(recent.data, station)
        st.plotly_chart(fig_overview, use_container_width=True)

    # Solo
    col1, col2 = st.columns(2)
    with col1:
        if recent.success and recent.data is not None:
            fig_soil = plot_nasa_power_soil_moisture(recent.data, station)
            st.plotly_chart(fig_soil, use_container_width=True)

    with col2:
        if recent.success and recent.data is not None:
            fig_water = plot_nasa_power_water_balance(recent.data, station)
            st.plotly_chart(fig_water, use_container_width=True)

    # Histórico longo
    if historico.success and historico.data is not None:
        st.markdown("### 📈 Histórico Longo (Anos)")
        df_hist = historico.data
        fig_hist = make_subplots(rows=2, cols=1, subplot_titles=('Precipitação Anual', 'Temp Média Anual'))

        annual_precip = df_hist.groupby(df_hist['data'].dt.year)['precipitacao_mm'].sum()
        fig_hist.add_trace(go.Bar(x=annual_precip.index, y=annual_precip.values, name='Precipitação'), row=1, col=1)

        annual_temp = df_hist.groupby(df_hist['data'].dt.year)['t2m_media'].mean()
        fig_hist.add_trace(go.Scatter(x=annual_temp.index, y=annual_temp.values, mode='lines+markers', name='Temp Média', line=dict(color=ASI_COLORS['warning'])), row=2, col=1)

        fig_hist.update_layout(get_asi_layout(f"📈 Histórico {years} Anos — {station}", height=500))
        st.plotly_chart(fig_hist, use_container_width=True)


@analytics_error_boundary("Erro ao carregar IBGE SIDRA")
def _render_ibge_sidra_tab() -> None:
    from src.api.ibge_sidra import (
        fetch_sidra_consolidado_cached,
        fetch_sidra_consolidado_todos_pe_cached,
        fetch_sidra_rendimento_todos_pe_cached,
        fetch_sidra_escolaridade_todos_pe_cached,
        fetch_sidra_ivs_composto_pe_cached,
    )

    # Opção para escolher entre municípios-chave (rápido) ou todos os 185 (completo)
    modo = st.radio(
        "Modo de carregamento",
        ["Municípios-chave (14) - Rápido", "Todos os 185 municípios - Completo"],
        horizontal=True,
        key="ibge_modo",
        help="Municípios-chave: RMR + interior estratégico. Todos: 185 municípios de PE (busca sob demanda)"
    )

    with st.spinner("Carregando IBGE SIDRA..."):
        if "Todos" in modo:
            consolidated = fetch_sidra_consolidado_todos_pe_cached()
        else:
            consolidated = fetch_sidra_consolidado_cached()

    if consolidated.success and consolidated.data is not None:
        df = consolidated.data

        # Métricas
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("🏙️ Municípios", len(df))
        col2.metric("👥 Pop Total", f"{df['populacao_total'].sum():,.0f}")
        col3.metric("🚿 Saneamento Médio", f"{df['perc_saneamento_adequado'].mean():.1f}%")
        col4.metric("⚠️ Vuln. Média", f"{df['perc_vulnerabilidade'].mean():.1f}%")

        # Gráficos
        tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["👥 População", "🚿 Saneamento", "⚠️ Vulnerabilidade (Legado)", "💰 Rendimento", "🎓 Escolaridade", "📊 IVS Composto (IPEA)"])

        with tab1:
            fig_pop = plot_ibge_sidra_population(df)
            st.plotly_chart(fig_pop, use_container_width=True)

        with tab2:
            fig_san = plot_ibge_sidra_sanitation(df)
            st.plotly_chart(fig_san, use_container_width=True)

        with tab3:
            st.markdown("#### ⚠️ Vulnerabilidade (Legado) — **Limitação Conhecida**")
            st.warning("""
            **Esta vulnerabilidade é baseada APENAS em saneamento + população (fórmula simplificada).**
            
            **Por que os valores estão em 0% ou 100%?**
            - A API antiga do IBGE SIDRA (apisidra.ibge.gov.br) **não expande as dimensões de saneamento** (D4-D9: tipo de esgotamento, água, etc.)
            - A variável `1000381` (% domicílios adequados) retorna **sempre 100%** pois só vem o total agregado
            - Fórmula legada: `Vulnerabilidade = (100 - saneamento) * (pop / max_pop)` → com saneamento=100% → vulnerabilidade=0%
            
            **Use a aba "📊 IVS Composto (IPEA)" para vulnerabilidade realista** (baseada em renda, educação, infraestrutura, demográfica).
            """)
            fig_vuln = plot_ibge_sidra_vulnerability(df)
            st.plotly_chart(fig_vuln, use_container_width=True)

        with tab4:
            st.markdown("#### 💰 Rendimento Médio Mensal (Censo 2022)")
            with st.spinner("Carregando rendimento..."):
                rend_resp = fetch_sidra_rendimento_todos_pe_cached()
            if rend_resp.success and rend_resp.data is not None:
                rend_df = rend_resp.data
                st.dataframe(rend_df.head(20), use_container_width=True)
            else:
                st.warning(f"Não foi possível carregar rendimento: {rend_resp.error}")

        with tab5:
            st.markdown("#### 🎓 Escolaridade dos Responsáveis (Censo 2022)")
            with st.spinner("Carregando escolaridade..."):
                esc_resp = fetch_sidra_escolaridade_todos_pe_cached()
            if esc_resp.success and esc_resp.data is not None:
                esc_df = esc_resp.data
                st.dataframe(esc_df.head(20), use_container_width=True)
            else:
                st.warning(f"Não foi possível carregar escolaridade: {esc_resp.error}")

        with tab6:
            st.markdown("#### 📊 IVS Composto — Índice de Vulnerabilidade Social (Metodologia IPEA/IBGE)")
            st.info("""
            **Metodologia:** IVS = 0.25×Renda + 0.25×Educação + 0.30×Infraestrutura + 0.20×Demográfica
            
            - **Renda:** Inverso da renda média (log scale)
            - **Educação:** % sem instrução, fundamental incompleto, etc.
            - **Infraestrutura:** Saneamento adequado, água rede, esgoto rede
            - **Demográfica:** Densidade populacional, domicílios inadequados
            
            **Classificação:** CRÍTICA (≥70), ALTA (50-69), MODERADA (30-49), BAIXA (15-29), MUITO BAIXA (<15)
            """)
            with st.spinner("Calculando IVS Composto..."):
                ivs_resp = fetch_sidra_ivs_composto_pe_cached()
            if ivs_resp.success and ivs_resp.data is not None:
                ivs_df = ivs_resp.data
                
                # Verificar colunas necessárias
                required_cols = ['perc_vulnerabilidade_ivs', 'classe_vulnerabilidade_ivs', 'nome']
                missing_cols = [c for c in required_cols if c not in ivs_df.columns]
                if missing_cols:
                    st.error(f"Dados do IVS incompletos. Colunas faltando: {missing_cols}")
                    st.info(f"Colunas disponíveis: {list(ivs_df.columns)}")
                else:
                    # Métricas resumo
                    col1, col2, col3, col4 = st.columns(4)
                    col1.metric("🏙️ Municípios", len(ivs_df))
                    col2.metric("⚠️ IVS Médio", f"{ivs_df['perc_vulnerabilidade_ivs'].mean():.1f}%")
                    col3.metric("🔴 Críticos", f"{(ivs_df['classe_vulnerabilidade_ivs'] == 'CRITICA').sum()}")
                    col4.metric("🟢 Muito Baixa", f"{(ivs_df['classe_vulnerabilidade_ivs'] == 'MUITO BAIXA').sum()}")
                    
                    # Gráfico de barras horizontais - Top 20 mais vulneráveis
                    fig_ivs = go.Figure(go.Bar(
                        y=ivs_df.head(20)['nome'],
                        x=ivs_df.head(20)['perc_vulnerabilidade_ivs'],
                        orientation='h',
                        marker_color=[{
                            'CRITICA': '#8B0000', 'ALTA': '#FF4500', 'MODERADA': '#FFD700',
                            'BAIXA': '#1E90FF', 'MUITO BAIXA': '#ADD8E6'
                        }.get(c, '#5A7A8A') for c in ivs_df.head(20)['classe_vulnerabilidade_ivs']],
                        hovertemplate='%{y}<br>IVS: %{x:.1f}%<extra></extra>',
                    ))
                    fig_ivs.update_layout(
                        get_asi_layout("🔴 Top 20 Municípios — Maior Vulnerabilidade (IVS Composto)", height=600),
                        xaxis_title="IVS Composto (%)",
                        yaxis={'categoryorder': 'total ascending'},
                    )
                    st.plotly_chart(fig_ivs, use_container_width=True)
                    
                    # Distribuição por classe
                    classe_counts = ivs_df['classe_vulnerabilidade_ivs'].value_counts()
                    fig_dist = go.Figure(go.Bar(
                        x=classe_counts.index,
                        y=classe_counts.values,
                        marker_color=['#8B0000', '#FF4500', '#FFD700', '#1E90FF', '#ADD8E6'],
                        hovertemplate='%{x}: %{y} municípios<extra></extra>',
                    ))
                    fig_dist.update_layout(
                        get_asi_layout("📊 Distribuição de Municípios por Classe de Vulnerabilidade", height=350),
                        xaxis_title="Classe",
                        yaxis_title="Nº Municípios",
                    )
                    st.plotly_chart(fig_dist, use_container_width=True)
                    
                    # Tabela completa
                    st.markdown("### 📋 IVS Composto — Todos os 185 Municípios")
                    display_cols = ['nome', 'regiao', 'populacao', 'renda_media_responsavel', 
                            'ivs_renda', 'ivs_educacao', 'ivs_infra', 'ivs_demografica',
                            'perc_vulnerabilidade_ivs', 'classe_vulnerabilidade_ivs']
                    available_cols = [c for c in display_cols if c in ivs_df.columns]
                    st.dataframe(
                        ivs_df[available_cols],
                        use_container_width=True,
                        column_config={
                            'nome': 'Município',
                            'regiao': 'Região',
                            'populacao': st.column_config.NumberColumn('População', format="%d"),
                            'renda_media_responsavel': st.column_config.NumberColumn('Renda Média (R$)', format="%.2f"),
                            'ivs_renda': st.column_config.NumberColumn('IVS Renda', format="%.3f"),
                            'ivs_educacao': st.column_config.NumberColumn('IVS Educação', format="%.3f"),
                            'ivs_infra': st.column_config.NumberColumn('IVS Infraestrutura', format="%.3f"),
                            'ivs_demografica': st.column_config.NumberColumn('IVS Demográfica', format="%.3f"),
                            'perc_vulnerabilidade_ivs': st.column_config.NumberColumn('IVS Composto (%)', format="%.1f"),
                            'classe_vulnerabilidade_ivs': 'Classe',
                        },
                    )
            else:
                st.error(f"Falha ao calcular IVS: {ivs_resp.error}")
                st.info("Verifique se o arquivo de componentes IVS existe em data/curated/ivs_componentes_pe.parquet")

        # Tabela
        st.markdown("### 📋 Dados Consolidados")
        st.dataframe(
            df[['municipio', 'populacao_total', 'perc_saneamento_adequado', 'perc_vulnerabilidade', 'classe_vulnerabilidade']],
            use_container_width=True,
            column_config={
                'municipio': 'Município',
                'populacao_total': st.column_config.NumberColumn('População', format="%d"),
                'perc_saneamento_adequado': st.column_config.NumberColumn('Saneamento (%)', format="%.1f"),
                'perc_vulnerabilidade': st.column_config.NumberColumn('Vulnerabilidade (%)', format="%.1f"),
                'classe_vulnerabilidade': 'Classe',
            },
        )
    else:
        st.error(f"Falha ao carregar IBGE SIDRA: {consolidated.error}")
        st.info("A API do IBGE SIDRA pode estar temporariamente indisponível (503). Tente novamente mais tarde.")


@analytics_error_boundary("Erro no comparativo")
def _render_comparativo_tab() -> None:
    from src.api.ibge_sidra import (
        fetch_sidra_ivs_composto_pe_cached,
        get_ivs_composto_pe,
    )
    from src.api.open_meteo import fetch_precipitacao_pe_cached
    from src.api.nasa_power import fetch_nasa_power_pe_cached

    st.markdown("### 🔄 Comparativo Multi-Fonte")
    st.info("""
    **Análise integrada cruzando dados de múltiplas fontes:**
    - **TWI × Precipitação**: Topografia (TWI) vs Chuva observada (Open-Meteo/NASA)
    - **Vulnerabilidade × Risco Hidrológico**: IVS Social (IBGE) vs Umidade solo/Precip (NASA)
    - **Série Temporal Unificada**: Todas fontes alinhadas por data/município
    - **Alertas Compostos**: Thresholds multi-indicador para ação
    """)

    # Carregar datasets base
    with st.spinner("Carregando datasets para comparativo..."):
        ivs_resp = fetch_sidra_ivs_composto_pe_cached(_version="v2")
        ivs_df = ivs_resp.data if ivs_resp.success else None

        # Carregar TWI local
        try:
            twi_df = pd.read_parquet('data/curated/twi_municipios_pe.parquet')
        except Exception as e:
            st.error(f"Erro ao carregar TWI: {e}")
            twi_df = None

    if ivs_df is None or twi_df is None:
        st.warning("Dados insuficientes para comparativo. Verifique IVS e TWI.")
        return

    # Verificar colunas necessárias antes do merge
    required_ivs = ['codigo_ibge', 'nome', 'perc_vulnerabilidade_ivs', 'classe_vulnerabilidade_ivs']
    required_twi = ['codigo_ibge', 'twi', 'classe_risco_cod', 'classe_risco_label']
    
    missing_ivs = [c for c in required_ivs if c not in ivs_df.columns]
    missing_twi = [c for c in required_twi if c not in twi_df.columns]
    
    if missing_ivs:
        st.error(f"IVS incompleto. Colunas faltando: {missing_ivs}. Disponíveis: {list(ivs_df.columns)}")
        return
    if missing_twi:
        st.error(f"TWI incompleto. Colunas faltando: {missing_twi}. Disponíveis: {list(twi_df.columns)}")
        return

    # Merge IVS + TWI por codigo_ibge
    merged = ivs_df.merge(
        twi_df[['codigo_ibge', 'twi', 'classe_risco_cod', 'classe_risco_label']], 
        on='codigo_ibge', 
        how='left',
        validate='1:1'
    )
    
    if merged.empty:
        st.warning("Merge IVS+TWI resultou vazio. Verifique códigos IBGE.")
        return

    # Abas do comparativo
    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 TWI × Precipitação", 
        "🔴 Vuln. Social × Risco Hidrológico", 
        "📈 Série Temporal Unificada", 
        "🚨 Alertas Compostos"
    ])

    # ==================== ABA 1: TWI × PRECIPITAÇÃO ====================
    with tab1:
        st.markdown("#### 🌧️ TWI × Precipitação (Correlação Topografia-Chuva)")
        st.markdown("""
        **Hipótese:** Municípios com TWI alto (zonas de acumulação topográfica) tendem a ter 
        maior precipitação efetiva e maior risco de alagamento quando chove.
        """)

        # Seletor de município para detalhar
        col1, col2 = st.columns([1, 3])
        with col1:
            mun_sel = st.selectbox(
                "Município para detalhe",
                merged['nome'].sort_values().tolist(),
                key="twi_prec_mun"
            )
            mun_data = merged[merged['nome'] == mun_sel].iloc[0]

        with col2:
            st.markdown(f"**{mun_sel}** | Região: {mun_data.get('regiao', 'N/A')} | "
                       f"TWI: {mun_data.get('twi', 0):.1f} ({mun_data.get('classe_risco_label', 'N/A')}) | "
                       f"IVS: {mun_data.get('perc_vulnerabilidade_ivs', 0):.1f}% ({mun_data.get('classe_vulnerabilidade_ivs', 'N/A')})")

        # Buscar precipitação do município selecionado (últimos 30 dias)
        with st.spinner("Carregando precipitação..."):
            om_resp = fetch_precipitacao_pe_cached(mun_sel, days_back=30)
            np_resp = fetch_nasa_power_pe_cached(mun_sel)

        # Gráfico scatter TWI vs Precipitação média (todos municípios com dados)
        st.markdown("##### Correlação TWI × Precipitação Média (30 dias)")

        # Coletar precipitação média para amostra de municípios (cache-friendly)
        @st.cache_data(ttl=3600, show_spinner=False)
        def get_precip_sample():
            """Amostra de precipitação para correlação."""
            from src.api.open_meteo import OpenMeteoClient
            client = OpenMeteoClient()
            # Usa 15 municípios representativos (3 por região)
            amostra = merged.groupby('regiao').head(3)['nome'].tolist()
            resultados = {}
            for m in amostra:
                resp = client.fetch_precipitation(m, days_back=30)
                if resp.success and resp.data is not None:
                    resultados[m] = resp.data['precipitacao_mm'].mean()
            return resultados

        precip_sample = get_precip_sample()

        if precip_sample:
            corr_df = merged[merged['nome'].isin(precip_sample.keys())].copy()
            corr_df['precip_media_30d'] = corr_df['nome'].map(precip_sample)

            # Scatter plot
            fig_scatter = go.Figure()
            for reg in corr_df['regiao'].unique():
                sub = corr_df[corr_df['regiao'] == reg]
                fig_scatter.add_trace(go.Scatter(
                    x=sub['twi'],
                    y=sub['precip_media_30d'],
                    mode='markers',
                    name=reg,
                    marker=dict(size=10, opacity=0.7),
                    text=sub['nome'],
                    hovertemplate='%{text}<br>TWI: %{x:.1f}<br>Precip: %{y:.1f} mm<extra></extra>',
                ))

            # Linha de tendência
            if len(corr_df) > 2:
                z = np.polyfit(corr_df['twi'], corr_df['precip_media_30d'], 1)
                x_trend = np.linspace(corr_df['twi'].min(), corr_df['twi'].max(), 100)
                fig_scatter.add_trace(go.Scatter(
                    x=x_trend,
                    y=z[0] * x_trend + z[1],
                    mode='lines',
                    name=f'Tendência (r={corr_df["twi"].corr(corr_df["precip_media_30d"]):.2f})',
                    line=dict(dash='dash', color='red'),
                ))

            fig_scatter.update_layout(
                get_asi_layout("TWI × Precipitação Média (30d) — Amostra Representativa", height=500),
                xaxis_title="TWI (Índice Topográfico)",
                yaxis_title="Precipitação Média 30d (mm)",
            )
            st.plotly_chart(fig_scatter, use_container_width=True)

            # Correlação numérica
            r = corr_df['twi'].corr(corr_df['precip_media_30d'])
            col1, col2, col3 = st.columns(3)
            col1.metric("Correlação (Pearson)", f"{r:.3f}")
            col2.metric("Municípios na amostra", len(corr_df))
            col3.metric("p-valor approx", f"{2 * (1 - abs(r)):.3f}")

        # Série temporal do município selecionado
        st.markdown(f"##### Série Temporal: {mun_sel} — Últimos 30 dias")
        if om_resp.success and om_resp.data is not None:
            df_om = om_resp.data
            fig_ts = go.Figure()
            fig_ts.add_trace(go.Bar(
                x=df_om['data'],
                y=df_om['precipitacao_mm'],
                name='Open-Meteo (mm)',
                marker_color='#1E90FF',
                opacity=0.7,
            ))
            if np_resp.success and np_resp.data is not None:
                df_np = np_resp.data
                fig_ts.add_trace(go.Bar(
                    x=df_np['data'],
                    y=df_np['precipitacao_mm'],
                    name='NASA POWER (mm)',
                    marker_color='#FF4500',
                    opacity=0.7,
                ))
            fig_ts.update_layout(
                get_asi_layout(f"Precipitação Diária — {mun_sel}", height=350),
                xaxis_title="Data",
                yaxis_title="Precipitação (mm)",
                barmode='group',
            )
            st.plotly_chart(fig_ts, use_container_width=True)

    # ==================== ABA 2: VULN SOCIAL × RISCO HIDROLÓGICO ====================
    with tab2:
        st.markdown("#### 🔴 Vulnerabilidade Social (IVS) × Risco Hidrológico")
        st.markdown("""
        **Matriz de Risco Composto:** Cruzamento entre vulnerabilidade social (IBGE/IVS) 
        e indicadores hidrológicos (NASA POWER: umidade solo, precipitação).
        
        **Quadrantes de Prioridade:**
        - 🔴 **CRÍTICO**: IVS Alto + Risco Hidrológico Alto → Ação Imediata
        - 🟠 **ALTO**: IVS Alto + Risco Mod / IVS Mod + Risco Alto → Monitoramento Intensivo  
        - 🟡 **MODERADO**: Combinações intermediárias → Atenção
        - 🟢 **BAIXO**: IVS Baixo + Risco Baixo → Rotina
        """)

        # Buscar dados hidrológicos recentes (NASA POWER) para amostra
        @st.cache_data(ttl=3600, show_spinner="Carregando dados hidrológicos NASA...")
        def get_hydro_sample():
            from src.api.nasa_power import NASA_POWER_Client
            client = NASA_POWER_Client()
            # 20 municípios representativos
            amostra = merged.groupby('regiao').head(4)['nome'].tolist()
            resultados = {}
            for m in amostra:
                resp = client.fetch_agrometeorologia(m)
                if resp.success and resp.data is not None:
                    df = resp.data
                    # Médias recentes (últimos 7 dias)
                    recent = df.tail(7)
                    resultados[m] = {
                        'umidade_superficial': recent['umidade_solo_superficial'].mean(),
                        'umidade_radicular': recent['umidade_solo_radicular'].mean(),
                        'umidade_perfil': recent['umidade_solo_perfil'].mean(),
                        'precip_total': recent['precipitacao_mm'].sum(),
                    }
            return resultados

        hydro_sample = get_hydro_sample()

        if hydro_sample:
            # Merge com IVS + TWI
            risk_df = merged[merged['nome'].isin(hydro_sample.keys())].copy()
            
            # Adicionar indicadores hidrológicos
            for key in ['umidade_superficial', 'umidade_radicular', 'umidade_perfil', 'precip_total']:
                risk_df[f'hydro_{key}'] = risk_df['nome'].map({k: v[key] for k, v in hydro_sample.items()})

            # Score de risco hidrológico (0-100)
            # Combina: umidade solo (peso 0.5) + precipitação (peso 0.3) + TWI normalizado (peso 0.2)
            twi_norm = (risk_df['twi'] - risk_df['twi'].min()) / (risk_df['twi'].max() - risk_df['twi'].min()) * 100
            umid_norm = (risk_df['hydro_umidade_perfil'] - risk_df['hydro_umidade_perfil'].min()) / \
                        (risk_df['hydro_umidade_perfil'].max() - risk_df['hydro_umidade_perfil'].min() + 1e-6) * 100
            precip_norm = (risk_df['hydro_precip_total'] - risk_df['hydro_precip_total'].min()) / \
                          (risk_df['hydro_precip_total'].max() - risk_df['hydro_precip_total'].min() + 1e-6) * 100

            risk_df['risco_hidrologico'] = (0.5 * umid_norm + 0.3 * precip_norm + 0.2 * twi_norm).round(1)

            # Matriz de risco: IVS vs Risco Hidrológico
            fig_matrix = go.Figure()

            # Definir quadrantes
            ivs_med = risk_df['perc_vulnerabilidade_ivs'].median()
            hid_med = risk_df['risco_hidrologico'].median()

            for _, row in risk_df.iterrows():
                ivs = row['perc_vulnerabilidade_ivs']
                hid = row['risco_hidrologico']
                
                if ivs >= ivs_med and hid >= hid_med:
                    color, symbol = '#8B0000', 'square'
                    quad = 'CRÍTICO'
                elif ivs >= ivs_med and hid < hid_med:
                    color, symbol = '#FF4500', 'triangle-up'
                    quad = 'ALTO (Social)'
                elif ivs < ivs_med and hid >= hid_med:
                    color, symbol = '#FFD700', 'triangle-down'
                    quad = 'ALTO (Hidro)'
                else:
                    color, symbol = '#1E90FF', 'circle'
                    quad = 'MODERADO/BAIXO'

                fig_matrix.add_trace(go.Scatter(
                    x=[ivs],
                    y=[hid],
                    mode='markers',
                    name=quad,
                    marker=dict(size=14, color=color, symbol=symbol, line=dict(width=1, color='white')),
                    text=row['nome'],
                    hovertemplate='<b>%{text}</b><br>IVS: %{x:.1f}%<br>Risco Hidro: %{y:.1f}<br>Quadrante: ' + quad + '<extra></extra>',
                    showlegend=False,
                ))

            # Linhas de mediana
            fig_matrix.add_hline(y=hid_med, line_dash="dash", line_color="gray", opacity=0.5)
            fig_matrix.add_vline(x=ivs_med, line_dash="dash", line_color="gray", opacity=0.5)

            # Anotações dos quadrantes
            fig_matrix.add_annotation(x=ivs_med*1.5, y=hid_med*1.5, text="🔴 CRÍTICO", showarrow=False, font=dict(size=12, color="#8B0000"))
            fig_matrix.add_annotation(x=ivs_med*0.5, y=hid_med*1.5, text="🟠 ALTO (Hidro)", showarrow=False, font=dict(size=12, color="#FFD700"))
            fig_matrix.add_annotation(x=ivs_med*1.5, y=hid_med*0.5, text="🟠 ALTO (Social)", showarrow=False, font=dict(size=12, color="#FF4500"))
            fig_matrix.add_annotation(x=ivs_med*0.5, y=hid_med*0.5, text="🟢 BAIXO", showarrow=False, font=dict(size=12, color="#1E90FF"))

            fig_matrix.update_layout(
                get_asi_layout("Matriz de Risco: IVS Social × Risco Hidrológico", height=550),
                xaxis_title="IVS Composto (%) — Vulnerabilidade Social",
                yaxis_title="Risco Hidrológico (Score 0-100)",
                showlegend=False,
            )
            st.plotly_chart(fig_matrix, use_container_width=True)

            # Tabela de priorização
            st.markdown("##### 📋 Priorização de Municípios (Top 20 Risco Composto)")
            risk_df['risco_composto'] = (0.6 * risk_df['perc_vulnerabilidade_ivs'] + 0.4 * risk_df['risco_hidrologico']).round(1)
            
            # Classificação de prioridade
            def class_prioridade(r):
                if r >= 75:
                    return "🔴 CRÍTICA"
                elif r >= 60:
                    return "🟠 ALTA"
                elif r >= 40:
                    return "🟡 MODERADA"
                else:
                    return "🟢 BAIXA"

            risk_df['prioridade'] = risk_df['risco_composto'].apply(class_prioridade)

            display_df = risk_df[['nome', 'regiao', 'perc_vulnerabilidade_ivs', 'classe_vulnerabilidade_ivs',
                                  'twi', 'classe_risco_label', 'risco_hidrologico', 'risco_composto', 'prioridade']].copy()
            display_df = display_df.sort_values('risco_composto', ascending=False).head(20)

            st.dataframe(
                display_df,
                use_container_width=True,
                column_config={
                    'nome': 'Município',
                    'regiao': 'Região',
                    'perc_vulnerabilidade_ivs': st.column_config.NumberColumn('IVS (%)', format="%.1f"),
                    'classe_vulnerabilidade_ivs': 'Classe IVS',
                    'twi': st.column_config.NumberColumn('TWI', format="%.1f"),
                    'classe_risco_label': 'Classe TWI',
                    'risco_hidrologico': st.column_config.NumberColumn('Risco Hidro', format="%.1f"),
                    'risco_composto': st.column_config.NumberColumn('Risco Composto', format="%.1f"),
                    'prioridade': 'Prioridade',
                },
            )

    # ==================== ABA 3: SÉRIE TEMPORAL UNIFICADA ====================
    with tab3:
        st.markdown("#### 📈 Série Temporal Unificada Multi-Fonte")
        st.markdown("""
        **Alinhamento temporal:** Dados de Open-Meteo, NASA POWER e IBGE (estático) 
        sincronizados por data e município.
        """)

        col1, col2 = st.columns([1, 2])
        with col1:
            mun_ts = st.selectbox(
                "Município",
                merged['nome'].sort_values().tolist(),
                key="ts_mun"
            )
            dias = st.slider("Dias de histórico", 7, 90, 30, key="ts_dias")

        with col2:
            st.markdown(f"**{mun_ts}** — Comparativo multi-fonte")

        with st.spinner("Carregando séries temporais..."):
            om_ts = fetch_precipitacao_pe_cached(mun_ts, days_back=dias)
            np_ts = fetch_nasa_power_pe_cached(mun_ts)

        if om_ts.success and np_ts.success:
            df_om = om_ts.data
            df_np = np_ts.data

            # Merge por data
            df_merged = df_om[['data', 'precipitacao_mm', 'temperatura_2m_media', 'temperatura_2m_max', 'temperatura_2m_min']].copy()
            
            # Adicionar variáveis NASA (merge por data mais próxima)
            np_vars = df_np[['data', 'umidade_solo_superficial', 'umidade_solo_radicular', 
                            'umidade_solo_perfil', 'rad_solar_todo_céu_kwh_m2_dia', 
                            'vento_velocidade_10m', 'pressao_superficie_kpa']].copy()
            
            df_final = df_merged.merge(np_vars, on='data', how='outer').sort_values('data')

            # Gráfico multi-eixo
            fig = make_subplots(
                rows=4, cols=1,
                shared_xaxes=True,
                subplot_titles=('Precipitação (mm)', 'Temperatura (°C)', 'Umidade Solo (%)', 'Radiação Solar / Vento / Pressão'),
                vertical_spacing=0.05,
                row_heights=[0.3, 0.25, 0.25, 0.2],
            )

            # Precipitação
            fig.add_trace(go.Bar(
                x=df_final['data'], y=df_final['precipitacao_mm'],
                name='Precipitação', marker_color='#1E90FF', opacity=0.7
            ), row=1, col=1)

            # Temperatura
            fig.add_trace(go.Scatter(
                x=df_final['data'], y=df_final['temperatura_2m_max'],
                name='Temp Máx', line=dict(color='#FF4500', width=1)
            ), row=2, col=1)
            fig.add_trace(go.Scatter(
                x=df_final['data'], y=df_final['temperatura_2m_media'],
                name='Temp Média', line=dict(color='#FFD700', width=2)
            ), row=2, col=1)
            fig.add_trace(go.Scatter(
                x=df_final['data'], y=df_final['temperatura_2m_min'],
                name='Temp Mín', line=dict(color='#1E90FF', width=1)
            ), row=2, col=1)

            # Umidade solo
            fig.add_trace(go.Scatter(
                x=df_final['data'], y=df_final['umidade_solo_superficial'],
                name='Superficial', line=dict(color='#00BFFF', width=1)
            ), row=3, col=1)
            fig.add_trace(go.Scatter(
                x=df_final['data'], y=df_final['umidade_solo_radicular'],
                name='Radicular', line=dict(color='#32CD32', width=2)
            ), row=3, col=1)
            fig.add_trace(go.Scatter(
                x=df_final['data'], y=df_final['umidade_solo_perfil'],
                name='Perfil', line=dict(color='#8B4513', width=1)
            ), row=3, col=1)

            # Radiação + Vento + Pressão (eixo secundário)
            fig.add_trace(go.Scatter(
                x=df_final['data'], y=df_final['rad_solar_todo_céu_kwh_m2_dia'],
                name='Rad Solar (kWh/m²)', line=dict(color='#FF8C00', width=2), yaxis='y4'
            ), row=4, col=1)
            fig.add_trace(go.Scatter(
                x=df_final['data'], y=df_final['vento_velocidade_10m'] * 10,
                name='Vento 10m (×10)', line=dict(color='#9370DB', width=1, dash='dot'), yaxis='y4'
            ), row=4, col=1)
            fig.add_trace(go.Scatter(
                x=df_final['data'], y=df_final['pressao_superficie_kpa'] / 10,
                name='Pressão (÷10)', line=dict(color='#696969', width=1, dash='dash'), yaxis='y4'
            ), row=4, col=1)

            fig.update_layout(
                get_asi_layout(f"Série Temporal Unificada — {mun_ts} ({dias} dias)", height=800),
                hovermode='x unified',
            )
            fig.update_yaxes(title_text="mm", row=1, col=1)
            fig.update_yaxes(title_text="°C", row=2, col=1)
            fig.update_yaxes(title_text="%", row=3, col=1)
            fig.update_yaxes(title_text="Escala mista", row=4, col=1)

            st.plotly_chart(fig, use_container_width=True)

            # Estatísticas resumo
            st.markdown("##### 📊 Estatísticas do Período")
            col1, col2, col3, col4, col5 = st.columns(5)
            col1.metric("🌧️ Precip Total", f"{df_final['precipitacao_mm'].sum():.1f} mm")
            col2.metric("🌡️ Temp Média", f"{df_final['temperatura_2m_media'].mean():.1f} °C")
            col3.metric("💧 Umidade Solo Média", f"{df_final['umidade_solo_radicular'].mean():.1f}%")
            col4.metric("☀️ Rad Solar Média", f"{df_final['rad_solar_todo_céu_kwh_m2_dia'].mean():.2f} kWh/m²")
            col5.metric("💨 Vento Médio", f"{df_final['vento_velocidade_10m'].mean():.1f} m/s")

    # ==================== ABA 4: ALERTAS COMPOSTOS ====================
    with tab4:
        st.markdown("#### 🚨 Alertas Compostos Multi-Indicador")
        st.markdown("""
        **Sistema de alerta baseado em thresholds combinados:**
        - **Alerta Hidrológico**: Precipitação > 50mm/dia OU Umidade solo > 90%
        - **Alerta Social**: IVS CRÍTICO/ALTO + Precipitação alta
        - **Alerta Composto**: TWI ALTO/CRÍTICO + Precipitação + IVS Alto
        """)

        # Buscar dados recentes para alertas
        @st.cache_data(ttl=1800, show_spinner="Verificando alertas...")
        def check_alertas():
            from src.api.open_meteo import OpenMeteoClient
            from src.api.nasa_power import NASA_POWER_Client
            
            om_client = OpenMeteoClient()
            np_client = NASA_POWER_Client()
            
            # Verificar todos os 185 municípios (pode ser pesado - usa amostra de 30)
            amostra = merged.groupby('regiao').head(6)['nome'].tolist()
            alertas = []
            
            for m in amostra:
                # Dados recentes (últimos 3 dias)
                om_r = om_client.fetch_precipitation(m, days_back=3)
                np_r = np_client.fetch_agrometeorologia(m)
                
                if not (om_r.success and np_r.success):
                    continue
                    
                df_om = om_r.data
                df_np = np_r.data
                
                # Últimos valores
                precip_recente = df_om.tail(3)['precipitacao_mm'].max()
                umidade_perfil = df_np.tail(3)['umidade_solo_perfil'].mean()
                umidade_sup = df_np.tail(3)['umidade_solo_superficial'].mean()
                
                # Dados estáticos
                mun_info = merged[merged['nome'] == m].iloc[0]
                ivs = mun_info.get('perc_vulnerabilidade_ivs', 0)
                twi = mun_info.get('twi', 0)
                classe_twi = mun_info.get('classe_risco_cod', 'BAIXO')
                classe_ivs = mun_info.get('classe_vulnerabilidade_ivs', 'BAIXA')
                
                # Regras de alerta
                alertas_mun = []
                
                # Alerta Hidrológico
                if precip_recente > 50:
                    alertas_mun.append(("🔴 HIDROLÓGICO", f"Precipitação extrema: {precip_recente:.1f}mm"))
                elif precip_recente > 30:
                    alertas_mun.append(("🟠 HIDROLÓGICO", f"Precipitação alta: {precip_recente:.1f}mm"))
                
                if umidade_perfil > 90:
                    alertas_mun.append(("🔴 SOLO", f"Saturação perfil: {umidade_perfil:.1f}%"))
                elif umidade_perfil > 80:
                    alertas_mun.append(("🟠 SOLO", f"Umidade alta perfil: {umidade_perfil:.1f}%"))
                
                if umidade_sup > 95:
                    alertas_mun.append(("🔴 SUPERFÍCIE", f"Saturação superfície: {umidade_sup:.1f}%"))
                
                # Alerta Social-Hidrológico
                if classe_ivs in ['CRITICA', 'ALTA'] and precip_recente > 20:
                    alertas_mun.append(("🔴 COMPOSTO", f"IVS {classe_ivs} + Chuva {precip_recente:.1f}mm"))
                
                # Alerta Topográfico
                if classe_twi in ['CRITICO', 'ALTO'] and precip_recente > 15:
                    alertas_mun.append(("🟠 TOPOGRÁFICO", f"TWI {classe_twi} + Chuva {precip_recente:.1f}mm"))
                
                if alertas_mun:
                    for nivel, msg in alertas_mun:
                        alertas.append({
                            'municipio': m,
                            'regiao': mun_info.get('regiao', 'N/A'),
                            'nivel': nivel,
                            'mensagem': msg,
                            'precip_max': round(precip_recente, 1),
                            'umidade_perfil': round(umidade_perfil, 1),
                            'umidade_superficial': round(umidade_sup, 1),
                            'ivs': round(ivs, 1),
                            'classe_ivs': classe_ivs,
                            'twi': round(twi, 1),
                            'classe_twi': classe_twi,
                        })
            
            return pd.DataFrame(alertas)

        alertas_df = check_alertas()

        if not alertas_df.empty:
            # Contadores
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("🔴 Críticos", len(alertas_df[alertas_df['nivel'].str.contains('🔴')]))
            col2.metric("🟠 Atenção", len(alertas_df[alertas_df['nivel'].str.contains('🟠')]))
            col3.metric("🏙️ Municípios", alertas_df['municipio'].nunique())
            col4.metric("📋 Total Alertas", len(alertas_df))

            # Tabela de alertas
            st.markdown("##### 📋 Alertas Ativos")
            st.dataframe(
                alertas_df.sort_values(['municipio', 'nivel']),
                use_container_width=True,
                column_config={
                    'municipio': 'Município',
                    'regiao': 'Região',
                    'nivel': 'Nível',
                    'mensagem': 'Descrição',
                    'precip_max': st.column_config.NumberColumn('Precip Max (mm)', format="%.1f"),
                    'umidade_perfil': st.column_config.NumberColumn('Umidade Perfil (%)', format="%.1f"),
                    'umidade_superficial': st.column_config.NumberColumn('Umidade Sup (%)', format="%.1f"),
                    'ivs': st.column_config.NumberColumn('IVS (%)', format="%.1f"),
                    'classe_ivs': 'Classe IVS',
                    'twi': st.column_config.NumberColumn('TWI', format="%.1f"),
                    'classe_twi': 'Classe TWI',
                },
            )

            # Resumo por município
            st.markdown("##### 📍 Municípios com Alertas")
            mun_alertas = alertas_df.groupby('municipio').agg(
                n_alertas=('nivel', 'count'),
                n_criticos=('nivel', lambda x: x.str.contains('🔴').sum()),
                regiao=('regiao', 'first'),
                ivs=('ivs', 'first'),
                twi=('twi', 'first'),
            ).sort_values(['n_criticos', 'n_alertas'], ascending=False)

            st.dataframe(mun_alertas, use_container_width=True)
        else:
            st.success("✅ Nenhum alerta ativo nos municípios monitorados (amostra).")
            st.info("Os alertas são baseados em: Precip > 30-50mm, Umidade solo > 80-90%, IVS Alto/Crítico + Chuva, TWI Alto/Crítico + Chuva.")


# ════════════════════════════════════════════════════════════════════════════════
# COMPONENTE DE CRÉDITOS E ATRIBUIÇÃO
# ════════════════════════════════════════════════════════════════════════════════

@analytics_error_boundary("Erro ao carregar créditos")
def render_credits_panel() -> None:
    """Renderiza painel de créditos e atribuições de dados no sidebar ou expander."""
    with st.expander("📜 Créditos e Atribuições de Dados", expanded=False):
        st.markdown("""
        ### 📊 Provedores de Dados Utilizados
        
        **Dados Geoespaciais e Censitários Oficiais**
        - **IBGE** — Instituto Brasileiro de Geografia e Estatística
          - Malhas territoriais municipais (2024)
          - API SIDRA: tabelas agregadas (população, saneamento, domicílios)
          - **Microdados Censo 2022**: saneamento (D4-D9), rendimento, escolaridade
          - FTP: `ftp.ibge.gov.br/Censos/Censo_Demografico_2022/`
        - **CPRM** — Serviço Geológico do Brasil (geologia, risco geológico)
        - **ANA** — Agência Nacional de Águas (hidrologia, Hidroweb)
        - **APAC** — Agência Pernambucana de Águas e Clima (precipitação, alertas)
        - **SEINFRA-PE** — Secretaria de Infraestrutura (hidrografia, drenagem)
        - **Defesa Civil PE** — Ocorrências históricas (2010-2023)
        - **Prefeitura do Cabo de Santo Agostinho** — Limites bairros, PDDU
        
        **Dados Socioeconômicos e Vulnerabilidade**
        - **IPEA** — Instituto de Pesquisa Econômica Aplicada
          - **Atlas Brasil**: IDHM, vulnerabilidade social, renda, educação, longevidade
          - Dados Censo 2022 processados: renda per capita, anos de estudo, população vulnerável
          - API: `https://www.ipea.gov.br/atlasbrasil/`
        - **IBGE Censo 2022** — Setores censitários, vulnerabilidade social
        
        **Dados Meteorológicos e Agrometeorológicos**
        - **NASA POWER** — MERRA-2 reanalysis (1981-presente)
          - Precipitação, temperatura, umidade solo, radiação, vento
          - **ET0 (Penman-Monteith FAO-56)** calculado localmente
          - Balanço hídrico (P - ET0) e excedente hídrico acumulado
        - **Open-Meteo** — Forecast 7d + histórico + ensemble (ECMWF, GFS, ICON)
        - **INMET** — BDMEP (estações automáticas/convencionais validadas)
          - Usado para calibração ET0 e validação precipitação
          - API: `https://apitempo.inmet.gov.br/`
        - **CEMADEN** — Rede 1.500+ estações pluviométricas tempo real
          - Alertas geo-hidrológicos, validação alertas compostos
          - API: `https://api.cemaden.gov.br/`
        
        **Dados de Sensoriamento Remoto**
        - **NASA/USGS** — SRTM 30m DEM (topografia, TWI)
        - **ESA/Copernicus** — Sentinel-1 SAR (inundação real), Sentinel-2, WorldCover
        - **MapBiomas** — Coleção 8 (cobertura/uso solo 1985-2022, 30m)
        - **JAXA/METI** — ALOS AW3D30 DSM 30m
        - **CHIRPS/UCSB** — Precipitação quasi-global 0.05°
        
        **Validação**
        - **Sentinel-1 SAR** — Extensão real de inundação
        - **Defesa Civil PE** — Ocorrências consolidadas (2010-2023)
        
        ---
        
        ### 🛠️ Tecnologias Open Source
        **Core**: Python 3.11+, Streamlit, Pandas/Polars, DuckDB, PyProj, Plotly, Folium
        **WebGL**: React 18, Deck.gl 8.9+, MapLibre GL 4.7+, Vite 5, TypeScript 5.3+
        **Qualidade**: Ruff, MyPy strict, Pandera, Pytest, OpenTelemetry
        **Observabilidade**: Prometheus, Grafana, Tempo, Loki, Pyroscope
        **Docs**: MkDocs Material, Mermaid
        
        ---
        
        ### 📄 Licenças
        - **Código**: Apache License 2.0
        - **Dados IBGE**: Domínio público / Uso livre com atribuição
        - **Dados IPEA**: Dados abertos / Uso livre com atribuição
        - **Dados NASA/ESA/JAXA**: Domínio público / Creative Commons
        - **Dados INMET/CEMADEN/APAC**: Dados públicos governamentais
        - **Open-Meteo**: CC-BY 4.0 (atribuição obrigatória)
        
        ---
        
        **ASI v3.1** — Atlas de Suscetibilidade a Inundações  
        Desenvolvido por **Lúcio Lima** (FACEP) sob orientação do **Dr. Renilson Ramos**  
        GitHub: [@LuciolLima](https://github.com/LuciolLima)
        """)
        
        # Botão para abrir créditos completos
        if st.button("📄 Ver arquivo completo (docs/credits.md)", use_container_width=True):
            st.info("Arquivo completo em: `docs/credits.md`")


# ════════════════════════════════════════════════════════════════════════════════
# EXPORTS
# ════════════════════════════════════════════════════════════════════════════════

__all__ = [
    # Open-Meteo
    'plot_open_meteo_precipitation',
    'plot_open_meteo_temperature',
    'plot_open_meteo_multi_station',
    # NASA POWER
    'plot_nasa_power_overview',
    'plot_nasa_power_soil_moisture',
    'plot_nasa_power_water_balance',
    # IBGE SIDRA
    'plot_ibge_sidra_population',
    'plot_ibge_sidra_sanitation',
    'plot_ibge_sidra_vulnerability',
    # Hub
    'render_api_hub_dashboard',
    # Credits
    'render_credits_panel',
    # Utils
    'get_asi_layout',
    'apply_asi_style',
    'ASI_COLORS',
]
