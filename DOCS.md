# Documentação da Pipeline Forense Integrada

Esta documentação descreve a arquitetura e funcionamento da Pipeline Forense Integrada para investigação de fraudes em criptomoedas.

## Visão Geral

A Pipeline Forense Integrada é uma solução abrangente que automatiza a coleta, análise e correlação de dados provenientes de diferentes fontes (Telegram, Blockchain, Tokenomics) para investigar casos de fraude em criptomoedas.

## Estrutura do Projeto

```
forensic_investigation_pipeline/
├── telegram_pipeline/          # Módulo para análise de dados do Telegram
├── blockchain_pipeline/        # Módulo para análise de dados blockchain
├── tokenomics_pipeline/        # Módulo para análise de tokenomics
├── llm_analysis/               # Módulo para análise com IA
├── victim_analysis/            # Módulo para análise específica de vítimas
├── reporting/                  # Módulo para geração de relatórios
├── utils/                      # Funções utilitárias
├── templates/                  # Templates para relatórios
├── data/                       # Dados brutos e processados
├── tests/                      # Testes unitários e de integração
├── docs/                       # Documentação
├── main_investigation_pipeline.py  # Orquestrador principal
├── requirements.txt            # Dependências do projeto
├── README.md                  # Este arquivo
└── ...                        # Outros arquivos de configuração
```

## Componentes Principais

### 1. Coleta Multiplataforma

#### Telegram Pipeline
Responsável por coletar e analisar dados do Telegram, incluindo:
- Listagem de chats relevantes
- Diagnóstico de volume de mensagens
- Extração completa de mensagens
- Processamento de mídias
- Identificação de carteiras Ethereum mencionadas

#### Blockchain Pipeline
Responsável por coletar e analisar dados blockchain, incluindo:
- Transações de carteiras das vítimas
- Transações de carteiras do golpista
- Transações de carteiras mencionadas no Telegram
- Enriquecimento com preços históricos e labels

#### Tokenomics Pipeline
Responsável por coletar e analisar dados de tokenomics, incluindo:
- Documentos dos projetos ICO
- Whitepapers e tokenomics
- Supply total, vesting e cliff periods
- Datas TGE e unlock schedules

### 2. Análise Integrada com IA

#### LLM Analysis
Responsável por correlacionar dados heterogêneos usando IA:
- Classificação de mensagens suspeitas
- Correlação entre mensagens do Telegram e transações blockchain
- Geração de narrativas técnicas
- Detecção de novos padrões suspeitos

#### Victim Analysis
Responsável por analisar dados específicos de cada vítima:
- Cálculo de danos financeiros
- Rastreamento de fluxos de fundos
- Correlação com projetos ICO

### 3. Geração de Artefatos Personalizados

#### Reporting
Responsável por gerar relatórios e dossiês:
- Dossiês individuais por vítima
- Relatório consolidado do golpista
- Relatório judicial unificado

## Orquestração

O `main_investigation_pipeline.py` é o orquestrador principal que executa todas as fases da investigação de forma automatizada.

## Execução

Para executar a pipeline completa:

```bash
python main_investigation_pipeline.py
```

Ou usando Docker:

```bash
docker-compose up
```

## Configuração

Crie um arquivo `.env` baseado no `.env.example` com suas credenciais de API.

## Testes

Os testes podem ser executados com:

```bash
pytest
```

## Desenvolvimento

### Requisitos

- Python 3.8+
- Dependências listadas em `requirements.txt`

### Instalação

1. Criar um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

2. Instalar dependências:
```bash
pip install -r requirements.txt
```

### Estrutura de Desenvolvimento

Cada módulo da pipeline é desenvolvido como um componente independente, mas interconectado:

1. **telegram_pipeline/** - Contém o pipeline para coleta e análise de dados do Telegram
2. **blockchain_pipeline/** - Contém o pipeline para coleta e análise de dados blockchain
3. **tokenomics_pipeline/** - Contém o pipeline para coleta e análise de dados de tokenomics
4. **llm_analysis/** - Contém os componentes de análise com IA
5. **victim_analysis/** - Contém os componentes de análise específica de vítimas
6. **reporting/** - Contém os componentes de geração de relatórios e dossiês
7. **utils/** - Contém funções utilitárias compartilhadas
8. **templates/** - Contém templates para geração de relatórios
9. **tests/** - Contém testes unitários e de integração

### Contribuindo

1. Faça um fork do repositório
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Crie um novo Pull Request

### Padrões de Codificação

- Seguir PEP 8 para estilo de código Python
- Usar type hints quando possível
- Escrever docstrings para todas as funções e classes
- Manter funções pequenas e focadas em uma única responsabilidade
- Escrever testes para novas funcionalidades

### Fluxo de Trabalho

1. **Planejamento** - Definir funcionalidades e requisitos
2. **Implementação** - Desenvolver o código seguindo a arquitetura definida
3. **Testes** - Escrever e executar testes unitários e de integração
4. **Revisão** - Revisar o código e fazer ajustes necessários
5. **Documentação** - Atualizar a documentação conforme necessário
6. **Integração** - Integrar as mudanças na branch principal

## Licença

Este projeto está licenciado sob a licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.