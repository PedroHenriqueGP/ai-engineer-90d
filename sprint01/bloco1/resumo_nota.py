fornecedor = input("Fornecedor: ")
origem = input("Origem: ")
destino = input("Destino: ")
frete = float(input("Valor do frete: ")) # Com "1250,50", o input devolve o valor como string e o float falha porque está no padrão americano com . e não consegue converter o valor com a ,.
pedagio = float(input("Valor do pedágio: "))
total = frete + pedagio
print(f"Fornecedor: {fornecedor}")
print(f"Rota: {origem} -> {destino}")
print(f"Frete: R$ {frete:.2f}")
print(f"Pedágio: R$ {pedagio:.2f}")
print(f"Total: R$ {total:.2f}")