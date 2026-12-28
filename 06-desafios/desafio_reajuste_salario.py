
"""
CÁLCULO DE REAJUSTE SALARIAL

Uma empresa decidiu conceder reajustes salariais
aos funcionários de acordo com suas faixas salariais.

Regras de reajuste:

- Salários até R$ 280,00: aumento de 20%.
- Acima de R$ 280,00 até R$ 700,00: aumento de 15%.
- Acima de R$ 700,00 até R$ 1.500,00: aumento de 10%.
- Acima de R$ 1.500,00: aumento de 5%.

O programa deve informar:
- Salário antes do reajuste.
- Percentual de aumento.
- Valor do aumento.
- Novo salário.
"""

salario_atual = 1620
salario_novo = 0

if salario_atual > 0 and salario_atual <= 280:
    salario_novo = salario_atual + ( salario_atual*0.2)
    valor_aumento = (salario_novo - salario_atual)
    print(f'Salario antes do reajuste R${salario_atual:.2f} Reais\n'
          f'Teve reajuste de {20}%\n'
          f'Aumento de {valor_aumento:.2f} Reais\n'
          f'Sálario novo R${salario_novo:.2f} Reais\n')          
elif salario_atual > 280 and salario_atual <= 700:
    salario_novo = salario_atual + ( salario_atual*0.15)
    valor_aumento = (salario_novo - salario_atual)
    print(f'Salario antes do reajuste R${salario_atual:.2f} Reais\n'
          f'Teve reajuste de {15}%\n'
          f'Aumento de {valor_aumento:.2f} Reais\n'
          f'Sálario novo R${salario_novo:.2f} Reais\n')            
elif salario_atual > 700 and salario_atual <= 1500:
    salario_novo = salario_atual + ( salario_atual*0.10)
    valor_aumento = (salario_novo - salario_atual)
    print(f'Salario antes do reajuste R${salario_atual:.2f} Reais\n'
          f'Teve reajuste de {10}%\n'
          f'Aumento de {valor_aumento:.2f} Reais\n'
          f'Sálario novo R${salario_novo:.2f} Reais\n')
elif salario_atual > 1500:
    salario_novo = salario_atual + ( salario_atual*0.05)
    valor_aumento = (salario_novo - salario_atual)
    print(f'Salario antes do reajuste R${salario_atual:.2f} Reais\n'
          f'Teve reajuste de {5}%\n'
          f'Aumento de {valor_aumento:.2f} Reais\n'
          f'Sálario novo R${salario_novo:.2f} Reais\n')
else:
    print('DIGITE UM VALOR VALIDO !')