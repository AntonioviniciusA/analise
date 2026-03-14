# Lista de veículos
veiculos = [
    {"marca": "Toyota", "modelo": "Corolla", "preco": 120000, "ano": 2022},
    {"marca": "Honda", "modelo": "Civic", "preco": 110000, "ano": 2021},
    {"marca": "Ford", "modelo": "Ka", "preco": 60000, "ano": 2020},
    {"marca": "Chevrolet", "modelo": "Onix", "preco": 70000, "ano": 2023},
    {"marca": "Volkswagen", "modelo": "Gol", "preco": 50000, "ano": 2019}
]

# Exibindo todos os veículos
print("Veículos cadastrados:")
for v in veiculos:
    print(f"{v['marca']} {v['modelo']} - {v['preco']}")

# Calculando preço médio
total_preco = sum(v["preco"] for v in veiculos)
preco_medio = total_preco / len(veiculos)
print(f"\nPreço médio dos veículos: {int(preco_medio)}")

# Veículos acima da média
print("Veículos acima da média:")
for v in veiculos:
    if v["preco"] > preco_medio:
        print(f"{v['marca']} {v['modelo']} - {v['preco']}")