import os
import time

os.system("cls || clear")



avioes = [None] * 4          
assentos = [0] * 4           
reservas = []                


while True:
    print("""
    --- MENU SWEET FLIGHT ---
    1 - Registrar números dos aviões
    2 - Registrar assentos de cada avião
    3 - Reservar passagem
    4 - Consultar reservas por avião
    5 - Consultar reservas por passageiro
    6 - Encerrar
    """)

    try:
        opcao = int(input("Escolha uma opção: "))
    except:
        print("Entrada inválida!")
        time.sleep(1)
        os.system("cls || clear")
        continue

 
    if opcao == 1:
        print("\n--- Registrar Aviões ---")
        for i in range(4):
            avioes[i] = int(input(f"Número do avião {i+1}: "))

    
    elif opcao == 2:
        print("\n--- Registrar Assentos ---")
        for i in range(4):
            if avioes[i] is None:
                print("Cadastre primeiro os aviões!")
                break
            assentos[i] = int(input(f"Assentos do avião {avioes[i]}: "))

    
    elif opcao == 3:
        if len(reservas) >= 20:
            print("Limite de 20 reservas atingido!")
            continue

        numero = int(input("Número do avião: "))

        if numero not in avioes:
            print("Este avião não existe!")
            continue

        indice = avioes.index(numero)

        if assentos[indice] <= 0:
            print("Não há assentos disponíveis!")
            continue

        nome = input("Nome do passageiro: ")

        reservas.append((numero, nome))
        assentos[indice] -= 1

        print("Reserva realizada com sucesso!")

    elif opcao == 4:
        numero = int(input("Número do avião: "))

        if numero not in avioes:
            print("Este avião não existe!")
            continue

        print(f"\n--- Reservas do avião {numero} ---")
        encontrou = False

        for r in reservas:
            if r[0] == numero:
                print("- ", r[1])
                encontrou = True

        if not encontrou:
            print("Não há reservas para este avião.")

   
    elif opcao == 5:
        nome = input("Nome do passageiro: ")

        encontrou = False
        print(f"\n--- Reservas de {nome} ---")

        for r in reservas:
            if r[1].lower() == nome.lower():
                print(f"- Avião {r[0]}")
                encontrou = True

        if not encontrou:
            print("Nenhuma reserva encontrada para este passageiro.")


    elif opcao == 6:
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida!")

    input("\nPressione ENTER para continuar...")
    os.system("cls || clear")
