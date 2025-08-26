Hotéis para Contribuidores

## Bem-vindo!

Estamos felizes em recebê-lo como contribuidor para a Pipeline Forense Integrada. Todas as contribuições são bem-vindas, desde correções de bugs e melhorias de documentação até novos recursos.

## Como Contribuir

### Reportando Bugs

Antes de criar um novo issue, por favor:

1. Verifique se o bug já não foi reportado pesquisando no GitHub em [Issues](https://github.com/seu-usuario/forensic_investigation_pipeline/issues).
2. Se não encontrar um issue relacionado, [abra um novo issue](https://github.com/seu-usuario/forensic_investigation_pipeline/issues/new).
3. Inclua um título e uma descrição clara do problema.
4. Inclua o máximo de informações relevantes possível, como:
   - Versão do Python
   - Sistema operacional
   - Passos para reproduzir o problema
   - Logs ou mensagens de erro

### Sugerindo Melhorias

Sugestões de melhorias são bem-vindas! Para sugerir uma melhoria:

1. Primeiro, verifique se a melhoria já não foi sugerida.
2. [Abra um issue](https://github.com/seu-usuario/forensic_investigation_pipeline/issues/new) descrevendo a melhoria.
3. Explique claramente a melhoria e seu caso de uso.
4. Se possível, forneça exemplos de como a melhoria funcionaria.

### Contribuindo com Código

1. **Fork o repositório** e crie uma branch para sua contribuição:
   ```bash
   git checkout -b feature/nova-funcionalidade
   ```
   ou
   ```bash
   git checkout -b bugfix/correcao-importante
   ```

2. **Siga os padrões de codificação**:
   - Siga o estilo de código PEP 8
   - Use type hints quando possível
   - Escreva docstrings para todas as funções e classes
   - Mantenha funções pequenas e focadas em uma única responsabilidade

3. **Escreva testes**:
   - Adicione testes unitários para novas funcionalidades
   - Certifique-se de que todos os testes existentes continuam passando
   - Execute os testes com `make test` ou `pytest`

4. **Documente suas mudanças**:
   - Atualize o README.md se necessário
   - Adicione ou atualize a documentação técnica
   - Atualize os docstrings se necessário

5. **Commite suas mudanças**:
   ```bash
   git commit -am "Adiciona nova funcionalidade"
   ```

6. **Push para o branch**:
   ```bash
   git push origin feature/nova-funcionalidade
   ```

7. **Abra um Pull Request**:
   - Vá para o repositório no GitHub
   - Clique em "New pull request"
   - Selecione seu branch
   - Descreva suas mudanças em detalhes
   - Relacione issues relevantes

### Processo de Revisão

1. Todos os PRs são revisados por pelo menos um mantenedor
2. Feedback será fornecido para melhorias
3. Após aprovação, o PR será mergeado para a branch principal
4. O PR pode ser solicitado alterações antes da aprovação final

## Padrões de Codificação

### Python

- Siga o [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use type hints conforme [PEP 484](https://www.python.org/dev/peps/pep-0484/)
- Mantenha linhas com no máximo 88 caracteres
- Use nomes de variáveis e funções descritivos

### Estrutura de Diretórios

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
└── ...                        # Outros arquivos de configuração
```

### Commits

- Use mensagens de commit claras e concisas
- Siga o formato: "Verbo no infinitivo + descrição"
  - Ex: "Adiciona funcionalidade de extração de carteiras"
  - Ex: "Corrige bug na coleta de transações"
  - Ex: "Atualiza documentação do módulo de tokenomics"

### Testes

- Todos os novos recursos devem incluir testes
- Os testes devem cobrir casos de sucesso e falha
- Use pytest para escrever testes
- Mantenha a cobertura de testes acima de 80%

## Ambiente de Desenvolvimento

### Requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes do Python)

### Configuração

1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/forensic_investigation_pipeline.git
   cd forensic_investigation_pipeline
   ```

2. Crie um ambiente virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate  # No Windows: venv\Scripts\activate
   ```

3. Instale as dependências:
   ```bash
   make install
   # ou
   pip install -r requirements.txt
   ```

4. Instale as dependências de desenvolvimento:
   ```bash
   make dev
   # ou
   pip install pytest pytest-cov black flake8
   ```

### Comandos Úteis

- `make test` - Executa todos os testes
- `make test-unit` - Executa testes unitários
- `make test-int` - Executa testes de integração
- `make coverage` - Executa testes com cobertura
- `make format` - Formata o código com Black
- `make lint` - Verifica o estilo do código com Flake8

## Comunidade

### Comunicação

- Para discussões gerais, use os issues do GitHub
- Para discussões mais detalhadas, abra um issue específico

### Código de Conduta

Por favor, note que este projeto segue um Código de Conduta. Ao participar, você concorda em seguir suas diretrizes.

## Licença

Ao contribuir para este projeto, você concorda que suas contribuições serão licenciadas sob a Licença MIT.