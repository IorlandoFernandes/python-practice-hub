print("=== SIMULADOR DE CAIXA ELETRÔNICO ===")
print("Cédulas disponíveis: R$ 100, R$ 50, R$ 20, R$ 10 e R$ 5\n")

valor = int(input("Digite o valor do saque (entre R$ 10 e R$ 600): R$ "))

if 10 <= valor <= 600:
    print("São necessárias:")
    restante = valor

    if restante >= 100:
        n100 = restante // 100
        restante = restante % 100
        print(f"{n100} nota(s) de R$ 100")

    if restante >= 50:
        n50 = restante // 50
        restante = restante % 50
        print(f"{n50} nota(s) de R$ 50")

    if restante >= 10:
        n10 = restante // 10
        restante = restante % 10
        print(f"{n10} nota(s) de R$ 10")

    if restante >= 5:
        n5 = restante // 5
        restante = restante % 5
        print(f"{n5} nota(s) de R$ 5")

    if restante >= 1:
        print(f"{restante} nota(s) de R$ 1")
else:
    print("Informe um valor entre 10 e 600 reais.")
