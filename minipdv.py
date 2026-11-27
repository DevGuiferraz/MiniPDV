largura = 48

print("=" * largura)
print("BOAS VINDAS AO CLAUDPAY!".center(largura))
print("=" * largura)

lista = []

while True:
    nome_produto = input("Nome do produto: ").strip()

    while nome_produto == "":
        print("O nome do produto não pode ficar vazio.")
        nome_produto = input("Nome do produto: ").strip()

    while True:
        try:
            preco_produto = float(input("Preço do produto: R$ ").replace(",", "."))

            if preco_produto <= 0:
                print("Preço inválido. Digite um valor maior que zero.")
            else:
                break

        except ValueError:
            print("Preço inválido. Digite apenas números.")

    while True:
        try:
            qtdd_produto = int(input("Quantidade do produto: "))

            if qtdd_produto <= 0:
                print("A quantidade deve ser maior que zero.")
            else:
                break

        except ValueError:
            print("Quantidade inválida. Digite um número inteiro.")

    lista.append({
        "nome": nome_produto,
        "preco": preco_produto,
        "qtdd": qtdd_produto
    })

    while True:
        resposta = input("Adicionar outro produto? (s/n): ").strip().lower()

        if resposta == "s":
            break

        if resposta == "n":
            print("Finalizando cadastro de produtos.")
            break

        print("Resposta inválida. Digite apenas 's' ou 'n'.")

    if resposta == "n":
        break


# Calcula o subtotal da compra
subtotal = sum(
    produto["preco"] * produto["qtdd"]
    for produto in lista
)


# Aplica 10% de desconto somente quando o subtotal for maior que R$ 100,00
if subtotal > 200.01:
    desconto = 15
elif subtotal > 100.01:
    desconto = 10
elif subtotal > 50.01:
    desconto = 5
else:
    desconto = 0

total = subtotal - (subtotal * desconto / 100)

if desconto > 0:
    print(f"Desconto aplicado: {desconto}%")


# Exibe o cupom fiscal
print()
print("=" * largura)
print("CUPOM FISCAL".center(largura))
print("CLAUDPAY".center(largura))
print(f"{'ITEM':<24}{'QUANTIDADE':<12}{'PREÇO':>12}")
print("=" * largura)

for produto in lista:
    nome = produto["nome"][:23]
    quantidade = produto["qtdd"]
    preco = produto["preco"]

    print(f"{nome:<24}{quantidade:<12}{preco:>12.2f}")

print("-" * largura)

print(f"Subtotal: R$ {subtotal:.2f}")
print(f"Desconto: R$ {subtotal * desconto / 100:.2f}")
print(f"Percentual de desconto: {desconto}%")
print(f"{'TOTAL A PAGAR':<24}{'R$ ' + format(total, '.2f'):>12}")

print("=" * largura)