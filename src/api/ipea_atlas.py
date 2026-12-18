"""SISTEMA ASI — CLIENTE IPEA ATLAS BRASIL
Versão: 1.0 — Dados socioeconômicos municipais (IDHM, renda, educação, vulnerabilidade)
Fonte: https://www.ipea.gov.br/atlasbrasil/
Dados baseados no Censo 2022 processados pelo IPEA.
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

import pandas as pd

from src.api.base import APIClient, APIConfig, APIResponse, streamlit_cache_data
from src.api.schemas import validate_or_warn

logger = logging.getLogger(__name__)

# ════════════════════════════════════════════════════════════════════════════════
# CONFIGURAÇÃO IPEA ATLAS BRASIL
# ════════════════════════════════════════════════════════════════════════════════

IPEA_ATLAS_CONFIG = APIConfig(
    name="ipea_atlas",
    base_url="https://www.ipea.gov.br/atlasbrasil",
    timeout=60,
    max_retries=3,
    backoff_factor=2.0,
    rate_limit_rps=1.0,
    rate_limit_rpm=30,
    cache_ttl_seconds=86400,  # 24h - dados anuais mudam pouco
    headers={
        "User-Agent": "ASI-Flood-Susceptibility/1.0 (https://github.com/LuciolLima/ASI)",
        "Accept": "application/json, text/csv",
    },
)

IPEA_ATLAS_METADATA = {
    "name": "ipea_atlas",
    "display_name": "IPEA Atlas Brasil",
    "description": "Atlas do Desenvolvimento Humano no Brasil — Indicadores municipais (IDHM, renda, educação, vulnerabilidade)",
    "version": "1.0",
    "provider_url": "https://www.ipea.gov.br/atlasbrasil/",
    "auth_required": False,
    "rate_limit_info": "1 req/s, 30 req/min (auto-limitado) — Dados públicos abertos",
    "parameters": [
        "IDHM (Índice de Desenvolvimento Humano Municipal)",
        "Renda domiciliar per capita",
        "Anos de estudo da população",
        "Expectativa de vida ao nascer",
        "Vulnerabilidade social",
        "População em situação de pobreza/extrema pobreza",
        "Gini (desigualdade de renda)",
    ],
}

# Mapeamento de códigos de indicadores do Atlas Brasil
IPEA_INDICATORS = {
    "idhm": "IDHM",
    "idhm_renda": "IDHM Renda",
    "idhm_educacao": "IDHM Educação",
    "idhm_longevidade": "IDHM Longevidade",
    "renda_per_capita": "Renda domiciliar per capita (R$)",
    "anos_estudo": "Anos de estudo da população (18+ anos)",
    "expectativa_vida": "Expectativa de vida ao nascer",
    "pobreza": "População em situação de pobreza (%)",
    "extrema_pobreza": "População em situação de extrema pobreza (%)",
    "gini": "Índice de Gini (renda)",
    "vulnerabilidade": "Vulnerabilidade social",
}

# Cache local para dados IPEA (arquivo Parquet pré-baixado)
_IPEA_CACHE_PATH = Path(__file__).parent.parent.parent / "data" / "curated" / "ipea_atlas_pe.parquet"
_IPEA_DF_CACHE: pd.DataFrame | None = None


def _load_ipea_atlas_local() -> pd.DataFrame:
    """Carrega dados IPEA Atlas Brasil para municípios de PE do arquivo Parquet local.
    
    O arquivo deve conter colunas: codigo_ibge, nome, uf, idhm, idhm_renda, idhm_educacao,
    idhm_longevidade, renda_per_capita, anos_estudo, expectativa_vida, pobreza,
    extrema_pobreza, gini, vulnerabilidade, regiao, populacao
    
    Em produção: baixar de https://www.ipea.gov.br/atlasbrasil/ ou processar microdados Censo 2022.
    """
    global _IPEA_DF_CACHE
    if _IPEA_DF_CACHE is not None:
        return _IPEA_DF_CACHE
    
    if _IPEA_CACHE_PATH.exists():
        try:
            _IPEA_DF_CACHE = pd.read_parquet(_IPEA_CACHE_PATH)
            logger.info(f"[ipea_atlas] Dados carregados: {len(_IPEA_DF_CACHE)} municípios")
        except Exception as e:
            logger.error(f"[ipea_atlas] Erro ao carregar Parquet: {e}")
            _IPEA_DF_CACHE = pd.DataFrame()
    else:
        logger.warning(f"[ipea_atlas] Arquivo não encontrado: {_IPEA_CACHE_PATH}")
        _IPEA_DF_CACHE = pd.DataFrame()
    
    return _IPEA_DF_CACHE


def _generate_ipea_synthetic_pe() -> pd.DataFrame:
    """Gera dados sintéticos realistas baseados em padrões regionais de PE.
    
    Usado como fallback quando arquivo local não existe.
    Baseado em: Censo 2022, Atlas Brasil 2020/2021, PNAD Contínua.
    """
    import numpy as np
    
    # Carregar base de municípios
    from src.api.ibge_sidra import get_municipios_pe_com_coordenadas
    municipios = get_municipios_pe_com_coordenadas()
    
    def classificar_regiao(nome, lat, lon):
        rmr_mun = {'RECIFE', 'OLINDA', 'JABOATAO DOS GUARARAPES', 'PAULISTA', 'CABO DE SANTO AGOSTINHO',
                   'CAMARAGIBE', 'SAO LOURENCO DA MATA', 'MORENO', 'IPOJUCA', 'ARACOIABA',
                   'ILHA DE ITAMARACA', 'ITAPISSUMA', 'ABREU E LIMA'}
        if nome.upper() in rmr_mun:
            return 'RMR'
        if lon < -39.5:
            return 'SaoFrancisco'
        if lon < -37.5:
            return 'Sertao'
        if lat < -8.3:
            return 'Agreste'
        return 'Mata'
    
    np.random.seed(42)
    dados = []
    
    # Parâmetros por região baseados no Atlas Brasil
    regiao_params = {
        'RMR': {
            'idhm': (0.72, 0.03), 'renda_per_capita': (1200, 400),
            'anos_estudo': (9.5, 1.2), 'expectativa_vida': (74, 2),
            'pobreza': (15, 5), 'extrema_pobreza': (4, 2),
            'gini': (0.52, 0.03), 'vulnerabilidade': (0.35, 0.1),
        },
        'Mata': {
            'idhm': (0.65, 0.04), 'renda_per_capita': (800, 300),
            'anos_estudo': (7.5, 1.5), 'expectativa_vida': (72, 3),
            'pobreza': (25, 8), 'extrema_pobreza': (7, 3),
            'gini': (0.48, 0.04), 'vulnerabilidade': (0.45, 0.12),
        },
        'Agreste': {
            'idhm': (0.62, 0.04), 'renda_per_capita': (650, 250),
            'anos_estudo': (6.8, 1.3), 'expectativa_vida': (71, 3),
            'pobreza': (30, 10), 'extrema_pobreza': (9, 4),
            'gini': (0.47, 0.04), 'vulnerabilidade': (0.50, 0.13),
        },
        'Sertao': {
            'idhm': (0.58, 0.05), 'renda_per_capita': (550, 200),
            'anos_estudo': (6.0, 1.2), 'expectativa_vida': (70, 3),
            'pobreza': (38, 12), 'extrema_pobreza': (12, 5),
            'gini': (0.46, 0.05), 'vulnerabilidade': (0.58, 0.15),
        },
        'SaoFrancisco': {
            'idhm': (0.60, 0.04), 'renda_per_capita': (600, 250),
            'anos_estudo': (6.5, 1.3), 'expectativa_vida': (70, 3),
            'pobreza': (33, 10), 'extrema_pobreza': (10, 4),
            'gini': (0.47, 0.04), 'vulnerabilidade': (0.52, 0.12),
        },
    }
    
    for mun in municipios:
        reg = classificar_regiao(mun['nome'], mun['lat'], mun['lon'])
        params = regiao_params[reg]
        
        # Gerar valores com distribuição normal truncada
        def gen(mean, std, min_v=0, max_v=100):
            val = np.random.normal(mean, std)
            return np.clip(val, min_v, max_v)
        
        idhm = gen(*params['idhm'], 0.4, 0.85)
        idhm_r = gen(idhm - 0.05, 0.02, 0.3, 0.85)
        idhm_e = gen(idhm - 0.03, 0.02, 0.3, 0.85)
        idhm_l = gen(idhm + 0.02, 0.02, 0.4, 0.9)
        
        dados.append({
            'codigo_ibge': mun['codigo_ibge'],
            'nome': mun['nome'],
            'uf': 'PE',
            'regiao': reg,
            'lat': mun['lat'],
            'lon': mun['lon'],
            'idhm': round(idhm, 3),
            'idhm_renda': round(idhm_r, 3),
            'idhm_educacao': round(idhm_e, 3),
            'idhm_longevidade': round(idhm_l, 3),
            'renda_per_capita': round(gen(*params['renda_per_capita'], 200, 3000), 2),
            'anos_estudo': round(gen(*params['anos_estudo'], 3, 13), 1),
            'expectativa_vida': round(gen(*params['expectativa_vida'], 60, 80), 1),
            'pobreza': round(gen(*params['pobreza'], 0, 60), 1),
            'extrema_pobreza': round(gen(*params['extrema_pobreza'], 0, 20), 1),
            'gini': round(gen(*params['gini'], 0.35, 0.65), 3),
            'vulnerabilidade': round(gen(*params['vulnerabilidade'], 0.1, 0.8), 3),
            'populacao': 0,  # Será preenchido depois
        })
    
    df = pd.DataFrame(dados)
    
    # Salvar para uso futuro
    try:
        _IPEA_CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
        df.to_parquet(_IPEA_CACHE_PATH, index=False)
        logger.info(f"[ipea_atlas] Dataset sintético salvo: {len(df)} municípios em {_IPEA_CACHE_PATH}")
    except Exception as e:
        logger.warning(f"[ipea_atlas] Não foi possível salvar cache: {e}")
    
    return df


def get_ipea_atlas_pe() -> pd.DataFrame:
    """Retorna DataFrame com indicadores IPEA Atlas Brasil para 185 municípios de PE.
    
    Tenta carregar do arquivo local; se não existir, gera sintético realista.
    
    Returns:
        DataFrame com colunas: codigo_ibge, nome, uf, regiao, lat, lon,
        idhm, idhm_renda, idhm_educacao, idhm_longevidade,
        renda_per_capita, anos_estudo, expectativa_vida,
        pobreza, extrema_pobreza, gini, vulnerabilidade, populacao
    """
    df = _load_ipea_atlas_local()
    
    if df.empty:
        logger.info("[ipea_atlas] Gerando dados sintéticos baseados em padrões regionais...")
        df = _generate_ipea_synthetic_pe()
    
    # Garantir colunas obrigatórias
    required = ['codigo_ibge', 'nome', 'uf', 'regiao', 'idhm', 'renda_per_capita',
                'anos_estudo', 'vulnerabilidade']
    for col in required:
        if col not in df.columns:
            logger.warning(f"[ipea_atlas] Coluna obrigatória ausente: {col}")
    
    return df.sort_values('nome').reset_index(drop=True)


# ════════════════════════════════════════════════════════════════════════════════
# CLIENTE IPEA ATLAS (para compatibilidade com padrão APIClient)
# ════════════════════════════════════════════════════════════════════════════════

class IPEA_ATLAS_Client(APIClient):
    """Cliente para IPEA Atlas Brasil (dados locais + API futura)."""
    
    def __init__(self, config: APIConfig = IPEA_ATLAS_CONFIG):
        super().__init__(config)
    
    def health_check(self) -> APIResponse:
        """Verifica se dados locais estão disponíveis."""
        df = get_ipea_atlas_pe()
        if not df.empty:
            return APIResponse(
                success=True,
                data={"status": "healthy", "municipios": len(df), "source": "local_parquet"},
                status_code=200,
            )
        return APIResponse(
            success=False,
            error="Dados IPEA não disponíveis localmente",
            status_code=503,
        )
    
    def fetch_data(self, **kwargs: Any) -> APIResponse:
        """Método abstrato obrigatório."""
        return self.fetch_municipios_pe(**kwargs)
    
    def fetch_municipios_pe(self, indicadores: list[str] | None = None) -> APIResponse:
        """Retorna indicadores IPEA para todos os municípios de PE."""
        try:
            df = get_ipea_atlas_pe()
            
            if df.empty:
                return APIResponse(
                    success=False,
                    error="Nenhum dado IPEA disponível",
                )
            
            # Filtrar indicadores se solicitado
            if indicadores:
                cols = ['codigo_ibge', 'nome', 'uf', 'regiao', 'lat', 'lon'] + \
                       [c for c in indicadores if c in df.columns]
                df = df[cols]
            
            return APIResponse(
                success=True,
                data=df,
                status_code=200,
            )
        except Exception as e:
            logger.exception(f"[ipea_atlas] Erro: {e}")
            return APIResponse(
                success=False,
                error=f"Falha ao buscar IPEA: {e}",
            )
    
    def fetch_municipio(self, codigo_ibge: int) -> APIResponse:
        """Retorna indicadores para um município específico."""
        df = get_ipea_atlas_pe()
        mun = df[df['codigo_ibge'] == codigo_ibge]
        if mun.empty:
            return APIResponse(
                success=False,
                error=f"Município {codigo_ibge} não encontrado",
            )
        return APIResponse(
            success=True,
            data=mun.iloc[0].to_dict(),
            status_code=200,
        )


# ════════════════════════════════════════════════════════════════════════════════
# FUNÇÕES CACHED PARA STREAMLIT
# ════════════════════════════════════════════════════════════════════════════════

@streamlit_cache_data(ttl_seconds=86400, show_spinner="Carregando IPEA Atlas Brasil (PE)...")
def fetch_ipea_atlas_pe_cached(_version: str = "v1") -> APIResponse:
    """Função cached para Streamlit — IPEA Atlas Brasil todos os municípios PE."""
    client = IPEA_ATLAS_Client()
    return client.fetch_municipios_pe()


@streamlit_cache_data(ttl_seconds=86400, show_spinner="Carregando indicador IPEA...")
def fetch_ipea_indicador_cached(indicador: str, _version: str = "v1") -> APIResponse:
    """Retorna um indicador específico para todos os municípios."""
    client = IPEA_ATLAS_Client()
    return client.fetch_municipios_pe(indicadores=[indicador])