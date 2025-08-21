def algoritmo_amizade():
    print("Início")

    # Passo 1: Ligar
    ligacao = input("Ligou para a pessoa? (s/n) ").lower()

    if ligacao == "s":
        atendeu = input("A pessoa atendeu a ligação? (s/n) ").lower()
        if atendeu == "n":
            convidar = input("Convidar para refeição? (s/n) ").lower()
            if convidar == "s":
                print("Resultado do convite: Amizade concluída!")
                return
            else:
                print("Amizade não concluída.")
                return
        else:
            print("Amizade concluída diretamente!")
            return

    # Passo 2: Aceitou?
    aceitou = input("A pessoa aceitou o convite de encontro? (s/n) ").lower()
    if aceitou == "n":
        bebida = input("Oferecer bebida? (s/n) ").lower()
        if bebida == "s":
            recebeu = input("A pessoa aceitou a bebida? (s/n) ").lower()
            if recebeu == "s":
                escolha = input("Escolha a bebida (1 - Café, 2 - Chá, 3 - Chocolate): ")
                print(f"Bebida escolhida: {escolha}")
                print("Comece amizade!")
                return
            else:
                pergunta = input("Perguntar se está interessado em outra atividade? (s/n) ").lower()
                if pergunta == "s":
                    gostou = input("A pessoa gostou da proposta? (s/n) ").lower()
                    if gostou == "s":
                        print("Comece amizade!")
                        return
                    else:
                        print("Realizar interesse próprio.")
                        return
        else:
            print("Encerrar tentativa.")
            return
    else:
        print("Comece amizade!")
        return


algoritmo_amizade()