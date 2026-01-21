# Analisador de Fluxo de Caixa

Este é um aplicativo gráfico para calcular e analisar fluxos de caixa desenvolvido em Python com Streamlit.

## Funcionalidades

- Registro de transações financeiras (receitas e despesas)
- Análise financeira detalhada
- Visualização gráfica de receitas vs despesas
- Breakdown mensal das finanças
- Gráficos de fluxo de caixa acumulado
- Distribuição percentual de receitas e despesas

## Como Usar

### Executar o Aplicativo

```bash
streamlit run cash_flow_analyzer_streamlit.py
```

O aplicativo estará disponível em: http://localhost:8501

### Adicionar Transações

1. Preencha os campos:
   - **Data**: Selecione a data da transação
   - **Descrição**: Nome da transação (ex: "Venda de produto", "Aluguel")
   - **Tipo**: Selecione "Receita" ou "Despesa"
   - **Valor**: Valor monetário em Reais

2. Clique em "Adicionar Transação"

### Análises Disponíveis

- **Resumo Financeiro**: Receitas totais, despesas totais, saldo líquido
- **Breakdown Mensal**: Detalhes financeiros por mês
- **Gráficos**: Visualizações de barras e linhas para melhor compreensão
- **Distribuições**: Gráficos de pizza mostrando as principais fontes de receita e despesa

## Tecnologias Utilizadas

- Python
- Streamlit (interface web)
- Pandas (manipulação de dados)
- Matplotlib (visualização de dados)
- NumPy (cálculos numéricos)

## Estrutura do Projeto

- `cash_flow_analyzer_streamlit.py`: Código principal do aplicativo
- `requeriments.txt`: Dependências do projeto
- `README.md`: Este arquivo

## Instalação de Dependências

```bash
pip install -r requeriments.txt
```

## Observações

- O aplicativo mantém os dados na sessão atual do navegador
- Para manter os dados permanentemente, seria necessário implementar um sistema de armazenamento externo
- Os valores monetários são exibidos no formato brasileiro (R$)