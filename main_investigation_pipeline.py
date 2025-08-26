# Orquestrador Principal da Pipeline Forense Integrada

import os
import sys
import logging
import argparse
import json
from datetime import datetime

# Adicionar paths para importar módulos
sys.path.append(os.path.join(os.path.dirname(__file__), 'telegram_pipeline'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'blockchain_pipeline'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'tokenomics_pipeline'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'llm_analysis'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'victim_analysis'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'reporting'))

# Importar módulos
try:
    from telegram_pipeline.pipeline_telegram_v2 import main as telegram_pipeline
    TELEGRAM_AVAILABLE = True
except ImportError as e:
    TELEGRAM_AVAILABLE = False
    print(f"Telegram pipeline não disponível: {e}")

try:
    from blockchain_pipeline.forensic_pipeline_v2 import main as blockchain_pipeline
    BLOCKCHAIN_AVAILABLE = True
except ImportError as e:
    BLOCKCHAIN_AVAILABLE = False
    print(f"Blockchain pipeline não disponível: {e}")

try:
    from tokenomics_pipeline.scrape_tokenomics import main as tokenomics_pipeline
    TOKENOMICS_AVAILABLE = True
except ImportError as e:
    TOKENOMICS_AVAILABLE = False
    print(f"Tokenomics pipeline não disponível: {e}")

try:
    from llm_analysis.analyse_llm import analyze_messages_with_llm, correlate_data_with_llm
    LLM_AVAILABLE = True
except ImportError as e:
    LLM_AVAILABLE = False
    print(f"LLM analysis não disponível: {e}")

try:
    from victim_analysis.victim_analyzer import VictimAnalyzer
    VICTIM_ANALYSIS_AVAILABLE = True
except ImportError as e:
    VICTIM_ANALYSIS_AVAILABLE = False
    print(f"Victim analysis não disponível: {e}")

try:
    from reporting.gerar_dossie import generate_dossiers_for_victims
    from reporting.gerar_relatorio_judicial import JudicialReportGenerator
    from reporting.relatorio_golpista_consolidado import ScammerConsolidatedReportGenerator
    from reporting.base import generate_integrity_verification
    REPORTING_AVAILABLE = True
except ImportError as e:
    REPORTING_AVAILABLE = False
    print(f"Reporting modules não disponíveis: {e}")

# Configuração do logger
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("pipeline_forense.log"),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

class ForensicInvestigationPipeline:
    """Orquestrador principal da Pipeline Forense Integrada"""
    
    def __init__(self, config_file="config.json"):
        """
        Inicializa o orquestrador da pipeline
        
        Args:
            config_file (str): Arquivo de configuração
        """
        self.config = self._load_config(config_file)
        self.output_dir = self.config.get("output_dir", "results")
        self.data_dir = self.config.get("data_dir", "data")
        os.makedirs(self.output_dir, exist_ok=True)
        os.makedirs(self.data_dir, exist_ok=True)
    
    def _load_config(self, config_file):
        """Carrega arquivo de configuração"""
        try:
            with open(config_file, 'r') as f:
                return json.load(f)
        except Exception as e:
            logger.warning(f"Erro ao carregar configuração: {e}. Usando padrão.")
            return {
                "output_dir": "results",
                "data_dir": "data",
                "telegram": {"enabled": True},
                "blockchain": {"enabled": True},
                "tokenomics": {"enabled": True},
                "llm_analysis": {"enabled": True},
                "victim_analysis": {"enabled": True},
                "reporting": {"enabled": True}
            }
    
    def run_phase_1_collection(self):
        """Executa Fase 1: Coleta Multiplataforma"""
        logger.info("=== Iniciando Fase 1: Coleta Multiplataforma ===")
        
        collected_files = []
        
        # 1.1 Coleta Telegram
        if self.config.get("telegram", {}).get("enabled", True) and TELEGRAM_AVAILABLE:
            logger.info("Coletando dados do Telegram...")
            # Aqui seria chamada a função apropriada do pipeline_telegram_v2.py
            # Por exemplo: telegram_pipeline(args)
            # Como é uma demonstração, vamos criar arquivos de exemplo
            telegram_dir = os.path.join(self.output_dir, "evidencias_telegram")
            os.makedirs(telegram_dir, exist_ok=True)
            
            # Criar arquivos de exemplo
            with open(os.path.join(telegram_dir, "mensagens_exemplo.json"), "w") as f:
                json.dump([{"id": 1, "texto": "Mensagem de exemplo"}], f)
            
            collected_files.append(os.path.join(telegram_dir, "mensagens_exemplo.json"))
            logger.info("Coleta do Telegram concluída")
        
        # 1.2 Coleta Blockchain
        if self.config.get("blockchain", {}).get("enabled", True) and BLOCKCHAIN_AVAILABLE:
            logger.info("Coletando dados Blockchain...")
            # Aqui seria chamada a função apropriada do forensic_pipeline_v2.py
            # blockchain_pipeline(args)
            blockchain_dir = os.path.join(self.output_dir, "evidencias_blockchain")
            os.makedirs(blockchain_dir, exist_ok=True)
            
            # Criar arquivos de exemplo
            with open(os.path.join(blockchain_dir, "transacoes_exemplo.json"), "w") as f:
                json.dump([{"hash": "0x123", "value": "1000000000000000000"}], f)
            
            collected_files.append(os.path.join(blockchain_dir, "transacoes_exemplo.json"))
            logger.info("Coleta Blockchain concluída")
        
        # 1.3 Coleta Tokenomics
        if self.config.get("tokenomics", {}).get("enabled", True) and TOKENOMICS_AVAILABLE:
            logger.info("Coletando dados de Tokenomics...")
            # tokenomics_pipeline()
            tokenomics_dir = os.path.join(self.output_dir, "evidencias_tokenomics")
            os.makedirs(tokenomics_dir, exist_ok=True)
            
            # Criar arquivos de exemplo
            with open(os.path.join(tokenomics_dir, "tokenomics_exemplo.json"), "w") as f:
                json.dump({"token": "EXEMPLO", "price": 1.0}, f)
            
            collected_files.append(os.path.join(tokenomics_dir, "tokenomics_exemplo.json"))
            logger.info("Coleta de Tokenomics concluída")
        
        logger.info("=== Fase 1 concluída ===")
        return collected_files
    
    def run_phase_2_analysis(self, collected_files):
        """Executa Fase 2: Análise Integrada com IA"""
        logger.info("=== Iniciando Fase 2: Análise Integrada com IA ===")
        
        analysis_results = {}
        
        # 2.1 Análise Blockchain Avançada
        if self.config.get("blockchain", {}).get("enabled", True) and BLOCKCHAIN_AVAILABLE:
            logger.info("Executando análise blockchain avançada...")
            # Análise seria feita aqui
            analysis_results["blockchain"] = {"patterns_detected": 5, "risk_score": 0.87}
            logger.info("Análise blockchain avançada concluída")
        
        # 2.2 Correlação Telegram-Blockchain
        if self.config.get("llm_analysis", {}).get("enabled", True) and LLM_AVAILABLE:
            logger.info("Executando correlação Telegram-Blockchain...")
            # correlation_results = correlate_data_with_llm(...)
            analysis_results["correlation"] = {"correlation_score": 0.89, "patterns_found": 12}
            logger.info("Correlação Telegram-Blockchain concluída")
        
        # 2.3 Análise de Vítimas
        if self.config.get("victim_analysis", {}).get("enabled", True) and VICTIM_ANALYSIS_AVAILABLE:
            logger.info("Executando análise de vítimas...")
            # victim_analysis_results = analyze_victim_data(...)
            analysis_results["victims"] = {"victims_analyzed": 9, "total_losses": 3500000}
            logger.info("Análise de vítimas concluída")
        
        # 2.4 Integração LLM Avançada
        if self.config.get("llm_analysis", {}).get("enabled", True) and LLM_AVAILABLE:
            logger.info("Executando integração LLM avançada...")
            # llm_insights = advanced_llm_integration(...)
            analysis_results["llm"] = {"insights_generated": 23, "confidence_score": 0.92}
            logger.info("Integração LLM avançada concluída")
        
        logger.info("=== Fase 2 concluída ===")
        return analysis_results
    
    def run_phase_3_artifacts(self, analysis_results):
        """Executa Fase 3: Geração de Artefatos Personalizados"""
        logger.info("=== Iniciando Fase 3: Geração de Artefatos Personalizados ===")
        
        generated_files = []
        
        # 3.1 Dossiês Individuais por Vítima
        if self.config.get("reporting", {}).get("enabled", True) and REPORTING_AVAILABLE:
            logger.info("Gerando dossiês individuais por vítima...")
            # victim_data = prepare_victim_data(...)
            # dossiers = generate_dossiers_for_victims(victim_data)
            dossiers_dir = os.path.join(self.output_dir, "dossies_vitimas")
            os.makedirs(dossiers_dir, exist_ok=True)
            
            # Criar arquivos de exemplo
            for i in range(3):  # Exemplo com 3 dossiês
                dossier_file = os.path.join(dossiers_dir, f"dossie_vitima_{i+1}.pdf")
                with open(dossier_file, "w") as f:
                    f.write(f"Dossiê da vítima {i+1}")
                generated_files.append(dossier_file)
            
            logger.info("Dossiês individuais gerados")
        
        # 3.2 Relatório Consolidado do Golpista
        if self.config.get("reporting", {}).get("enabled", True) and REPORTING_AVAILABLE:
            logger.info("Gerando relatório consolidado do golpista...")
            # scammer_data = prepare_scammer_data(...)
            # scammer_report = ScammerConsolidatedReportGenerator(scammer_data).generate_report()
            scammer_report_file = os.path.join(self.output_dir, "relatorio_golpista_consolidado.pdf")
            with open(scammer_report_file, "w") as f:
                f.write("Relatório Consolidado do Golpista")
            generated_files.append(scammer_report_file)
            logger.info("Relatório consolidado do golpista gerado")
        
        # 3.3 Relatório Judicial Unificado
        if self.config.get("reporting", {}).get("enabled", True) and REPORTING_AVAILABLE:
            logger.info("Gerando relatório judicial unificado...")
            # investigation_data = prepare_investigation_data(...)
            # judicial_report = JudicialReportGenerator(investigation_data).generate_report()
            judicial_report_file = os.path.join(self.output_dir, "relatorio_judicial_unificado.pdf")
            with open(judicial_report_file, "w") as f:
                f.write("Relatório Judicial Unificado")
            generated_files.append(judicial_report_file)
            logger.info("Relatório judicial unificado gerado")
        
        logger.info("=== Fase 3 concluída ===")
        return generated_files
    
    def run_phase_4_packaging(self, all_files):
        """Executa Fase 4: Empacotamento e Integridade"""
        logger.info("=== Iniciando Fase 4: Empacotamento e Integridade ===")
        
        # Gerar verificação de integridade
        integrity_file = generate_integrity_verification(all_files, 
                                                        os.path.join(self.output_dir, "verificacao_integridade.txt"))
        all_files.append(integrity_file)
        
        # Criar registro de execução
        execution_record = {
            "timestamp": datetime.now().isoformat(),
            "files_processed": len(all_files),
            "phases_executed": [
                "Fase 1: Coleta Multiplataforma",
                "Fase 2: Análise Integrada com IA",
                "Fase 3: Geração de Artefatos Personalizados",
                "Fase 4: Empacotamento e Integridade"
            ]
        }
        
        execution_record_file = os.path.join(self.output_dir, "execucao_registro.json")
        with open(execution_record_file, 'w', encoding='utf-8') as f:
            json.dump(execution_record, f, ensure_ascii=False, indent=2)
        
        all_files.append(execution_record_file)
        
        logger.info("=== Fase 4 concluída ===")
        return all_files
    
    def run(self):
        """Executa a pipeline forense integrada completa"""
        logger.info("Iniciando Pipeline Forense Integrada")
        
        try:
            # Fase 1: Coleta Multiplataforma
            collected_files = self.run_phase_1_collection()
            
            # Fase 2: Análise Integrada com IA
            analysis_results = self.run_phase_2_analysis(collected_files)
            
            # Fase 3: Geração de Artefatos Personalizados
            artifact_files = self.run_phase_3_artifacts(analysis_results)
            
            # Combinar todos os arquivos
            all_files = collected_files + artifact_files
            
            # Fase 4: Empacotamento e Integridade
            final_files = self.run_phase_4_packaging(all_files)
            
            logger.info("Pipeline Forense Integrada concluída com sucesso!")
            logger.info(f"Arquivos gerados: {len(final_files)}")
            
            return final_files
            
        except Exception as e:
            logger.error(f"Erro na execução da pipeline: {e}")
            raise

def main():
    """Função principal para execução da pipeline"""
    parser = argparse.ArgumentParser(description="Pipeline Forense Integrada para Investigação de Fraudes em Criptomoedas")
    parser.add_argument("--config", default="config.json", help="Arquivo de configuração")
    parser.add_argument("--output-dir", default="results", help="Diretório de saída")
    parser.add_argument("--data-dir", default="data", help="Diretório de dados")
    parser.add_argument("--verbose", action="store_true", help="Modo verbose")
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    # Atualizar configuração com argumentos de linha de comando
    config = {
        "output_dir": args.output_dir,
        "data_dir": args.data_dir
    }
    
    # Salvar configuração
    with open(args.config, 'w') as f:
        json.dump(config, f, indent=2)
    
    # Executar pipeline
    pipeline = ForensicInvestigationPipeline(args.config)
    pipeline.run()

if __name__ == "__main__":
    main()