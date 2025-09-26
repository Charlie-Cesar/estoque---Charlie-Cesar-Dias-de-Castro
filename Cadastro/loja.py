estoque = {}

print("Qual opção deseja?")

print("1 - Cadastrar Produto")
print("2 - Excluir Produto")
print("3 - Lançar Produto")
print("4 - Visualizar Produto")
print("5 - Sair")

opcao = int(input("Digite a opção desejada: "))

while opcao != 5:

    if opcao == 1:
        print("Cadastrar Produto")
        nome = input("Digite o nome do produto: ")
        categoria = input("Qual a categoria do produto: ")
        preco = float(input("Digite o preço do produto: "))
        quantidade = int(input("Digite a quantidade do produto: "))
        estoque[nome] = {"quantidade": quantidade, "preco": preco, "categoria": categoria}
        print(f"Produto {nome} cadastrado com sucesso!")

    elif opcao == 2:
        print("Excluir Produto")
        nome = input("Digite o nome do produto a ser excluído: ")
        if nome in estoque:
            del estoque[nome]
            print(f"Produto {nome} excluído com sucesso!")
        else:
            print("Produto não encontrado.")

    elif opcao == 3:
        print("Lançar Produto")
        nome = input("Digite o nome do produto: ")
        if nome in estoque:
            quantidade = int(input("Digite a quantidade a ser lançada: "))
            if quantidade <= estoque[nome]["quantidade"]:
                estoque[nome]["quantidade"] += quantidade
                print(f"Produto {nome} lançado com sucesso!")
                print(f"Quantidade restante em estoque: {estoque[nome]['quantidade']}")
            else:
                print("Quantidade insuficiente em estoque.")
        else:
            print("Produto não encontrado.")

    elif opcao == 4:
        print("\nRelatório de Produtos Cadastrados:")
        if not estoque:
            print("Nenhum produto cadastrado.")
        else:
            for nome, dados in estoque.items():
                categoria = dados.get("categoria", "-")
                preco = dados["preco"]
                quantidade = dados["quantidade"]
                if quantidade < 5:
                    print(f"{nome} está com ESTOQUE BAIXO")
                print(f"{nome}, {categoria}, R$ {preco:.2f}, {quantidade}")

    opcao = int(input("Digite a opção desejada: "))

print("Saindo...")   