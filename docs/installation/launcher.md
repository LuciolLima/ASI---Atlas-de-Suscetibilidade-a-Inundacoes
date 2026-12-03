# Launcher Windows (`launch.bat`)

## Visão Geral

O `launch.bat` é um **launcher unificado** para Windows que automatiza toda a preparação e inicialização do ASI. É o método recomendado para usuários finais.

## Fluxo de Execução

```mermaid
flowchart TD
    START[Início] --> CHECK_PY[Verifica Python ≥ 3.12]
    CHECK_PY -->|Falha| ERR_PY[Erro: Python 3.12+ necessário]
    CHECK_PY -->|OK| CHECK_DATA[Verifica pasta data/]
    CHECK_DATA -->|Não existe| DOWNLOAD[Baixa data_V3.0-System.zip do GitHub Releases]
    CHECK_DATA -->|Existe| VERIFY[Verifica checksums SHA256]
    DOWNLOAD --> EXTRACT[Extrai ZIP para data/]
    EXTRACT --> VERIFY
    VERIFY -->|Falha| ERR_DATA[Erro: Dados corrompidos]
    VERIFY -->|OK| INSTALL[Instala/atualiza requirements.txt]
    INSTALL --> RUN[streamlit run app.py]
    RUN --> OPEN[Abria browser em localhost:8501]
```

## Código Principal

```bat
@echo off
chcp 65001 >nul
title ASI Launcher v3.1

echo ==========================================
echo  ASI - Atlas de Suscetibilidade a Inundacoes
echo  Launcher Windows v3.1
echo ==========================================
echo.

:: 1. Verifica Python
python --version 2>nul | findstr /R "3\.1[2-9] 3\.[2-9][0-9]" >nul
if errorlevel 1 (
    echo [ERRO] Python 3.12+ nao encontrado.
    echo Instale em: https://www.python.org/downloads/
    pause
    exit /b 1
)

:: 2. Verifica/baixa dados
if not exist "data" (
    echo [INFO] Baixando dados geoespaciais do GitHub Releases...
    curl -L -o data_V3.0-System.zip "https://github.com/LuciolLima/ASI---Atlas-de-Suscetibilidade-a-Inundacoes/releases/download/v3.1/data_V3.0-System.zip"
    if errorlevel 1 (
        echo [ERRO] Falha no download. Verifique conexao e release v3.1.
        pause
        exit /b 1
    )
    echo [INFO] Extraindo...
    tar -xf data_V3.0-System.zip
    del data_V3.0-System.zip
    ren data_V3.0 data
)

:: 3. Verifica integridade
if exist "scripts\verify_checksums.py" (
    python scripts\verify_checksums.py
    if errorlevel 1 (
        echo [ERRO] Falha na verificacao de integridade (SHA256).
        echo Reinicie para re-baixar.
        pause
        exit /b 1
    )
)

:: 4. Instala dependencias
echo [INFO] Verificando dependencias...
pip install -q -r requirements.txt

:: 5. Inicia app
echo [INFO] Iniciando ASI SIGWeb...
echo [INFO] Acesse: http://localhost:8501
echo.
start "" "http://localhost:8501"
streamlit run app.py --server.headless true
```

## Personalização

### Alterar Porta
```bat
streamlit run app.py --server.port 8502 --server.headless true
```

### Desabilitar Auto-Abrir Browser
```bat
:: Remova ou comente a linha:
:: start "" "http://localhost:8501"
```

### Modo Desenvolvimento (com reload)
```bat
streamlit run app.py --server.runOnSave true
```

## Solução de Problemas

| Problema | Causa | Solução |
|----------|-------|---------|
| "Python não encontrado" | Python não no PATH | Reinstalar Python marcando "Add to PATH" |
| "Falha no download" | Release não publicado / rede | Verificar GitHub Releases v3.1 existe |
| "Checksum falhou" | Arquivo corrompido | Deletar pasta `data/` e re-executar |
| "Porta em uso" | Outro processo na 8501 | Usar `--server.port 8502` |
| "Módulo não encontrado" | Venv não ativado | Launcher usa python global; certifique-se que pip install funcionou |

## Logs

O launcher exibe tudo no console. Para log em arquivo:
```bat
launch.bat > launch.log 2>&1
```
