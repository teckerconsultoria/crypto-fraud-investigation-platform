# Makefile para Pipeline Forense Integrada

# Variáveis
PYTHON = python3
PIP = pip
TEST_DIR = tests
COVERAGE_REPORT = htmlcov
COVERAGE_FILE = .coverage

# Cores para saída
RED = \033[0;31m
GREEN = \033[0;32m
YELLOW = \033[1;33m
NC = \033[0m # No Color

# Targets

.PHONY: help install test clean coverage docs tui

help:
	@echo "$(GREEN)Pipeline Forense Integrada - Makefile$(NC)"
	@echo ""
	@echo "$(YELLOW)Usage:$(NC)"
	@echo "  make install     - Instala dependências"
	@echo "  make tui         - Executa interface TUI (RECOMENDADO)"
	@echo "  make test        - Executa todos os testes"
	@echo "  make test-unit   - Executa testes unitários"
	@echo "  make test-int    - Executa testes de integração"
	@echo "  make test-sys    - Executa testes do sistema"
	@echo "  make coverage    - Executa testes com cobertura"
	@echo "  make clean       - Limpa arquivos temporários"
	@echo "  make docs        - Gera documentação"

install:
	@echo "$(GREEN)Instalando dependências...$(NC)"
	$(PIP) install -r requirements.txt

test:
	@echo "$(GREEN)Executando todos os testes...$(NC)"
	$(PYTHON) -m pytest $(TEST_DIR) -v

test-unit:
	@echo "$(GREEN)Executando testes unitários...$(NC)"
	$(PYTHON) -m pytest $(TEST_DIR)/unit -v

test-int:
	@echo "$(GREEN)Executando testes de integração...$(NC)"
	$(PYTHON) -m pytest $(TEST_DIR)/integration -v

test-sys:
	@echo "$(GREEN)Executando testes do sistema...$(NC)"
	$(PYTHON) -m pytest $(TEST_DIR)/system -v

test-telegram:
	@echo "$(GREEN)Executando testes do Telegram...$(NC)"
	$(PYTHON) -m pytest $(TEST_DIR)/unit/telegram -v

test-blockchain:
	@echo "$(GREEN)Executando testes da Blockchain...$(NC)"
	$(PYTHON) -m pytest $(TEST_DIR)/unit/blockchain -v

test-tokenomics:
	@echo "$(GREEN)Executando testes de Tokenomics...$(NC)"
	$(PYTHON) -m pytest $(TEST_DIR)/unit/tokenomics -v

test-llm:
	@echo "$(GREEN)Executando testes de LLM...$(NC)"
	$(PYTHON) -m pytest $(TEST_DIR)/unit/llm -v

test-victim:
	@echo "$(GREEN)Executando testes de análise de vítimas...$(NC)"
	$(PYTHON) -m pytest $(TEST_DIR)/unit/victim -v

test-reporting:
	@echo "$(GREEN)Executando testes de reporting...$(NC)"
	$(PYTHON) -m pytest $(TEST_DIR)/unit/reporting -v

coverage:
	@echo "$(GREEN)Executando testes com cobertura...$(NC)"
	$(PYTHON) -m pytest $(TEST_DIR) --cov=. --cov-report=html --cov-report=term

coverage-unit:
	@echo "$(GREEN)Executando testes unitários com cobertura...$(NC)"
	$(PYTHON) -m pytest $(TEST_DIR)/unit --cov=. --cov-report=html --cov-report=term

clean:
	@echo "$(GREEN)Limpando arquivos temporários...$(NC)"
	rm -rf $(COVERAGE_REPORT)
	rm -f $(COVERAGE_FILE)
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	rm -rf results/
	rm -rf data/

docs:
	@echo "$(GREEN)Gerando documentação...$(NC)"
	@echo "Documentação disponível em README.md, DOCS.md, TECH_DOCS.md, USAGE.md e TESTING.md"

run:
	@echo "$(GREEN)Executando pipeline...$(NC)"
	$(PYTHON) main_investigation_pipeline.py

tui:
	@echo "$(GREEN)Iniciando interface TUI...$(NC)"
	$(PYTHON) run_tui.py

run-telegram:
	@echo "$(GREEN)Executando pipeline do Telegram...$(NC)"
	$(PYTHON) telegram_pipeline/pipeline_telegram_v2.py

run-blockchain:
	@echo "$(GREEN)Executando pipeline da Blockchain...$(NC)"
	$(PYTHON) blockchain_pipeline/forensic_pipeline_v2.py

dev:
	@echo "$(GREEN)Instalando dependências de desenvolvimento...$(NC)"
	$(PIP) install -r requirements.txt
	$(PIP) install pytest pytest-cov black flake8

format:
	@echo "$(GREEN)Formatando código...$(NC)"
	black .

lint:
	@echo "$(GREEN)Verificando estilo do código...$(NC)"
	flake8 .

all: install test coverage docs

.PHONY: install test test-unit test-int test-sys coverage clean docs run run-telegram run-blockchain dev format lint all