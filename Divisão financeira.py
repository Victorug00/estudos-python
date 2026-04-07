def divisao(salario):
    porcentagens = {
        "Custos fixos": 0.35,
        "investimentos(longo prazo)": 0.25,
        "Metas(Curto, médio prazo)": 0.25,
        "Conforto": 0.1,
        "Conhecimento": 0.05
    }

    print(f'\nAlocação do salário de R${salario:.2f}\n')

    for categoria, porcentagem in porcentagens.items():
        valor = salario * porcentagem
        print(f"{categoria}: R${valor:.2f}")

salario = input('Qual foi sua renda esse mês? ')
salario_float = float(salario)

divisao(salario_float)