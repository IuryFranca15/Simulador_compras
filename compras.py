

lista_itens = []
lista_precos = []
item_mais_caro = ""
valor_mais_caro = 0
while True:
    try:

        item = input("que item deseja adicionar? \n")
        lista_itens.append(item)
        preco = float(input("qual o preco? \n"))
        lista_precos.append(preco)
        resposta = input("Deseja adicionar mais itens? \n").lower()
        if resposta == "nao":
            for i in range(len(lista_precos)):
                preco_atual = lista_precos[i]
                if preco_atual > valor_mais_caro:
                    valor_mais_caro = preco_atual
                    item_mais_caro = lista_itens[i]
            print(f"item mais caro: {item_mais_caro} custou {valor_mais_caro}")
            break
    except ValueError:
        print("Erro: Digite um número válido para o preço! \n")
        
        

    
