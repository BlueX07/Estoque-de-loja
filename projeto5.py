def estoque():
    estoque = 100
    opcao = -1
    
    while opcao != 0:
        print("1 - Entrada de produto")
        print("2 - Saída de produto")
        print("3 - Consulta estoque")
        print("0 - Encerrar")

        opcao = int(input("Escolha um opção: "))

        if opcao == 1:
            quantidade = int(input("Digite a quantidade que entrou: "))
            estoque += quantidade
            print("Entrada realizada.")

        elif opcao == 2:
            quantidade = int(input("Digite a quantidade que saiu: "))
            if quantidade <= estoque:
                estoque -= quantidade
                print("Saída realizada.")
            else:
                print("Saída inválida! Estoque insuficiente.")

        elif opcao == 3:
            print("Estoque atual: ", estoque)
        
        elif opcao != 0:
            print("Opção inválida.")

    print("Sistema encerrado.")

estoque()
