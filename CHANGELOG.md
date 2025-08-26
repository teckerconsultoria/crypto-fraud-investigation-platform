# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Professional Tkinter GUI interface (`run_gui.py`) with:
  - Real-time debug logging and transparent processing
  - Visual configuration management for API credentials  
  - Individual module execution controls
  - Evidence packaging with SHA256 integrity verification
  - Tabbed interface for configuration, pipeline, logs, and results

### Changed
- Updated README with professional formatting and security badges
- Enhanced requirements.txt with better dependency organization
- Improved .gitignore for forensic evidence protection
- Updated LICENSE with additional terms for forensic tools

### Deprecated
- Command-line only interface in favor of GUI with transparent monitoring

### Security
- Added comprehensive security policy (SECURITY.md)
- Enhanced API credential protection with .env file management
- Implemented evidence chain of custody features

## [1.0.0] - 2025-08-26

### Added

- Complete forensic investigation pipeline with modular architecture:
  - `telegram_pipeline/` - Telegram message extraction and analysis
  - `blockchain_pipeline/` - Ethereum blockchain transaction analysis  
  - `tokenomics_pipeline/` - Token economics data collection
  - `llm_analysis/` - AI-powered message classification and correlation
  - `victim_analysis/` - Individual victim loss analysis
  - `reporting/` - Professional report generation
  - `utils/` - Utility functions
  - `templates/` - Report templates
  - `data/` - Data directory
  - `tests/` - Comprehensive test suite
  - `docs/` - Documentation

- Funcionalidades principais:
  - Coleta de dados do Telegram com filtro por palavras-chave
  - Diagnóstico de volume de mensagens e mídias
  - Extração completa de mensagens com suporte a mídias
  - Exportação de dados em formatos JSON e CSV
  - Geração de relatórios PDF com gráficos
  - Suporte a OCR em imagens
  - Validação de URLs
  - Extração incremental com checkpoints
  - Coleta de transações blockchain via Etherscan API
  - Detecção de padrões suspeitos (burst, fan-out/in, round, micro)
  - Análise de interações com CEX/Mixers
  - Scoring de risco por transação
  - Detecção de MEV e padrões avançados
  - Análise cross-chain
  - Enriquecimento com preços históricos e labels
  - Scraping de whitepapers e documentos
  - Extração automática de informações de tokenomics
  - Coleta de preços históricos via CoinGecko
  - Análise de schedules de vesting e cliff
  - Correlação de promessas vs entregas
  - Classificação de mensagens suspeitas com LLM
  - Correlação entre dados do Telegram e blockchain
  - Geração de narrativas técnicas
  - Identificação de padrões comportamentais
  - Suporte a múltiplos provedores LLM (Groq, OpenAI)
  - Cálculo de danos financeiros por vítima
  - Rastreamento de fluxos de fundos
  - Correlação com projetos ICO
  - Análise de padrões de investimento
  - Geração de perfis de vítimas
  - Geração de dossiês personalizados por vítima
  - Geração de relatórios judiciais unificados
  - Geração de relatório consolidado do golpista
  - Templates configuráveis para todos os tipos de relatórios
  - Hashes SHA256 para verificação de integridade
  - Orquestrador principal para execução completa da pipeline

- Testes:
  - Testes unitários para todos os módulos
  - Testes de integração entre módulos
  - Testes do sistema completo
  - Testes de performance
  - Configuração do pytest
  - Makefile para execução fácil dos testes

- Documentação:
  - README.md com visão geral do projeto
  - Documentação técnica detalhada
  - Guia de uso
  - Documentação de testes
  - Contributing guide
  - Código de conduta
  - Licença MIT

- Configuração:
  - Arquivo de configuração JSON
  - Suporte a variáveis de ambiente
  - Requirements.txt com todas as dependências
  - Dockerfile e docker-compose.yml para containerização
  - .gitignore para controle de versão
  - .env.example para credenciais
  - Makefile para automação de tarefas
  - Configuração do Black para formatação de código
  - Configuração do pytest

### Melhorado

- Aprimoramento do pipeline_telegram_v2.py com:
  - Filtro por palavras-chave no Tab 1 (Listar Chats)
  - Exportação de lista de chats para CSV
  - Regex no diagnóstico (Tab 2)
  - Exportação de gráficos via Plotly
  - Integração com OCR (pytesseract) para mídias
  - Validação de URLs
  - Extração incremental com checkpoints

- Aprimoramento do script_estrutura_mensagens.py com:
  - Classificação automática de mensagens suspeitas
  - Integração com dados de carteiras e tokenomics

### Corrigido

- N/A (versão inicial)

### Removido

- N/A (versão inicial)

### Segurança

- Tratamento adequado de credenciais em variáveis de ambiente
- Hashes SHA256 para verificação de integridade dos dados
- Cadeia de custódia digital registrada