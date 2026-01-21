def analisar_fluxo_caixa(transacoes):
    """
    Analisa o fluxo de caixa com base nas transações fornecidas.

    :param transacoes: Lista de dicionários contendo 'tipo' ('receita' ou 'despesa') e 'valor'.
    :return: Dicionário com saldo total, receitas totais e despesas totais.
    """
    receitas = sum(t['valor'] for t in transacoes if t['tipo'] == 'receita')
    despesas = sum(t['valor'] for t in transacoes if t['tipo'] == 'despesa')
    saldo = receitas - despesas

    return {
        'saldo_total': saldo,
        'receitas_totais': receitas,
        'despesas_totais': despesas
    }

# Exemplo de uso
transacoes_exemplo = [
    {'tipo': 'receita', 'valor': 5000},
    {'tipo': 'despesa', 'valor': 2000},
    {'tipo': 'receita', 'valor': 1500},
    {'tipo': 'despesa', 'valor': 800}
]

resultado = analisar_fluxo_caixa(transacoes_exemplo)
print("Saldo Total:", resultado['saldo_total'])
print("Receitas Totais:", resultado['receitas_totais'])
print("Despesas Totais:", resultado['despesas_totais'])