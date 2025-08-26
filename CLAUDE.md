# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a comprehensive forensic investigation pipeline for cryptocurrency fraud analysis. The system collects, analyzes, and correlates data from multiple sources (Telegram, Blockchain, Tokenomics) to investigate cryptocurrency scams and fraud cases.

## Core Commands

### Development Setup
```bash
# Install dependencies
make install
# or
pip install -r requirements.txt

# Install development dependencies
make dev
```

### Testing
```bash
# Run all tests
make test
# or
pytest

# Run specific test suites
make test-unit          # Unit tests
make test-int           # Integration tests  
make test-sys           # System tests
make test-telegram      # Telegram pipeline tests
make test-blockchain    # Blockchain pipeline tests
make test-llm           # LLM analysis tests

# Run tests with coverage
make coverage
```

### Code Quality
```bash
# Format code
make format
# or
black .

# Lint code  
make lint
# or
flake8 .
```

### Pipeline Execution
```bash
# Run complete forensic pipeline (CLI)
make run
# or
python main_investigation_pipeline.py

# Run professional GUI interface (RECOMMENDED)
python run_gui.py

# Run individual components
make run-telegram       # Telegram analysis only
make run-blockchain     # Blockchain analysis only
```

### GUI Interface
```bash
# Launch professional graphical interface
python run_gui.py

# GUI Features:
# - Visual configuration management with .env handling
# - Real-time debug logging and process monitoring
# - Transparent pipeline execution with detailed progress
# - Individual module execution controls
# - Results viewer and evidence packaging
# - Professional investigator-focused interface
```

## Architecture Overview

The system follows a 4-phase modular architecture:

### Phase 1: Multi-Platform Data Collection
- **telegram_pipeline/**: Telegram message and media extraction with OCR support
- **blockchain_pipeline/**: Ethereum transaction analysis via Etherscan API  
- **tokenomics_pipeline/**: Token economics data from CoinGecko API

### Phase 2: Integrated AI Analysis
- **llm_analysis/**: LLM-powered message classification and data correlation
- **victim_analysis/**: Victim-specific loss analysis and pattern detection

### Phase 3: Personalized Artifact Generation  
- **reporting/**: PDF report generation with templates for victims, scammers, and judicial reports

### Phase 4: Packaging and Integrity
- Hash verification and evidence packaging for legal proceedings

## Key Components

### Main Orchestrator
- `main_investigation_pipeline.py`: Coordinates all pipeline phases and module interactions
- Uses graceful import handling for optional dependencies
- Supports phase-specific configuration via `config.json`

### Core Modules
- **Telegram Pipeline**: Uses Telethon for API access, supports incremental extraction with checkpoints
- **Blockchain Pipeline**: Integrates with Etherscan API and known scammer address databases  
- **LLM Analysis**: Configurable LLM providers (Groq/OpenAI) for message analysis
- **Reporting**: Template-based PDF generation with integrity verification

## Environment Configuration

Required `.env` file with API credentials:
```env
TELEGRAM_API_ID=your_api_id
TELEGRAM_API_HASH=your_api_hash  
TELEGRAM_PHONE=your_phone_number
ETHERSCAN_API_KEY=your_etherscan_key
COINGECKO_API_KEY=your_coingecko_key
GROQ_API_KEY=your_groq_key
```

## Testing Structure

- **tests/unit/**: Component-specific unit tests organized by module
- **tests/integration/**: Cross-module integration tests  
- **tests/system/**: Full pipeline end-to-end tests
- Uses pytest markers for targeted test execution (@telegram, @blockchain, @llm, etc.)

## Data Flow

1. **Collection**: Each pipeline module writes to `results/evidencias_[source]/`
2. **Analysis**: Processed data combined for correlation analysis
3. **Reporting**: Generated artifacts in `results/` with integrity verification
4. **Packaging**: SHA256 hashes for evidence chain of custody

## GUI Architecture

### Interface Structure
```
run_gui.py                      # Main Tkinter GUI application with professional interface
```

### GUI Components
- **Configuration Tab**: Visual API credential management with secure .env file handling
- **Pipeline Tab**: Real-time execution monitoring with transparent debug logging
- **Logs Tab**: Comprehensive logging viewer with export capabilities
- **Results Tab**: Evidence file management and packaging with integrity verification

### GUI Features
- **Transparent Processing**: Real-time debug output visible during execution
- **Module Control**: Individual module execution with detailed progress tracking
- **Professional Interface**: Investigator-focused design with tabbed organization
- **Evidence Management**: Automated packaging with SHA256 hash verification
- **Configuration Management**: Visual .env file creation and loading
- **API Testing**: Built-in connectivity testing for all configured APIs

### User Workflow
1. **Configuration**: Visual setup of API credentials and pipeline parameters via GUI forms
2. **Execution**: Launch full pipeline or individual modules with real-time debug monitoring
3. **Monitoring**: Watch detailed logs and progress updates during processing
4. **Analysis**: Browse generated reports and evidence files through integrated file manager
5. **Packaging**: Export evidence packages with integrity hashes for legal proceedings

## Important Notes

- This is defensive security tooling for fraud investigation only
- All modules handle missing dependencies gracefully with import error handling
- The system supports both individual module execution and full pipeline orchestration
- Evidence integrity is maintained through hash verification for legal proceedings
- **GUI provides professional interface with transparent processing, debug logging, and investigator-focused controls**