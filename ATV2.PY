def calcular_financiamento(preco, entrada, parcelas):
    """
    Calcula o valor da parcela de um financiamento com juros simples.
    """
    taxa = 0.015  # 1,5% ao mês
    valor_financiado = preco - entrada
    valor_total = valor_financiado * (1 + taxa * parcelas)
    parcela = valor_total / parcelas
    return parcela

# Lista de veículos
veiculos = [
    {"marca": "Toyota", "modelo": "Corolla", "preco": 120000, "ano": 2022},
    {"marca": "Honda", "modelo": "Civic", "preco": 110000, "ano": 2021},
    {"marca": "Ford", "modelo": "Ka", "preco": 60000, "ano": 2020},
    {"marca": "Chevrolet", "modelo": "Onix", "preco": 70000, "ano": 2023},
    {"marca": "Volkswagen", "modelo": "Gol", "preco": 50000, "ano": 2019}
]

# Exibe os veículos disponíveis
print("Veículos disponíveis:")
for i, veiculo in enumerate(veiculos):
    print(f"{i+1}. {veiculo['marca']} {veiculo['modelo']} ({veiculo['ano']}) - R$ {veiculo['preco']}")

# Solicita que o usuário escolha um veículo
escolha = int(input("Escolha o número do veículo que deseja financiar: "))
if escolha < 1 or escolha > len(veiculos):
    print("Escolha inválida.")
else:
    veiculo_escolhido = veiculos[escolha - 1]
    preco_veiculo = veiculo_escolhido["preco"]

    # Solicita dados do financiamento
    entrada = float(input("Digite o valor da entrada: "))
    parcelas = int(input("Digite o número de parcelas: "))

    # Valida número de parcelas
    if parcelas > 72:
        print("Número máximo de parcelas é 72.")
    else:
        valor_parcela = calcular_financiamento(preco_veiculo, entrada, parcelas)
        print(f"Valor da parcela: R$ {valor_parcela:.2f}")