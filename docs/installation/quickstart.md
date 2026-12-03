# Quick Start

## 1. Clone o Repositório

```bash
git clone https://github.com/LuciolLima/ASI---Atlas-de-Suscetibilidade-a-Inundacoes.git
cd ASI---Atlas-de-Suscetibilidade-a-Inundacoes
```

## 2. Execute o Launcher (Windows)

```bash
# Opção A: Duplo clique no arquivo
launch.bat

# Opção B: Terminal (PowerShell/CMD)
.\launch.bat
```

O launcher fará automaticamente:
- ✅ Valida versão Python (≥ 3.12)
- ✅ Verifica/renomeia `data_V3.0` → `data`
- ✅ Valida estrutura completa do projeto
- ✅ Instala dependências de `requirements.txt`
- ✅ Inicia SIGWeb em `http://localhost:8501`

## 3. Acesse no Navegador

Abra: **http://localhost:8501**

!!! tip "Primeira Execução"
    Na primeira execução, o launcher baixa o dataset geoespacial (~200 MB) do GitHub Releases. Requer conexão com internet. Execuções subsequentes usam cache local.

---

## Alternativa: Execução Manual

Se preferir não usar o launcher:

```bash
# 1. Criar venv
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/macOS

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Baixar dados (se não existirem)
# O app.py baixa automaticamente do GitHub Releases na primeira execução

# 4. Executar
streamlit run app.py
```

---

## Verificação de Saúde

Após iniciar, verifique se tudo funciona:

1. **Health Check Endpoint:**
   ```
   http://localhost:8501/?_health=1
   ```
   Deve retornar JSON: `{"status": "healthy", "version": "3.1", "data_loaded": true}`

2. **Interface Carregada:**
   - Título "ASI | Atlas de Suscetibilidade a Inundações" visível
   - Sidebar com controles de mapa, filtros, módulos analíticos
   - Mapa renderiza (selecione basemap "OSM" ou "CartoDB")

3. **Dados Carregados:**
   - Expanda "// MODELO CARTOGRÁFICO" → marque "Amostras TWI (Pontos)"
   - Pontos coloridos por classe TWI devem aparecer no mapa

---

## Próximos Passos

- [Interface Principal](../usage/interface.md)
- [Mapa Interativo](../usage/map.md)
- [Filtros Espaciais](../usage/filters.md)
- [Documentação Técnica In-App](../usage/dashboards.md#documentacao-tecnica-dtm)
