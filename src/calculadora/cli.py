from src.calculadora.operacoes import adicionar,subtrair,multiplicar,dividir



#==============================================================================================#
#                                 MENU DA CALCULADORA                                          #
#==============================================================================================#



   





def ler_numero():
   while True:
     try:
        entrada = input("Digite um número: ").strip()

        if not entrada:
            print("O campo não pode ficar vazio!")
            continue

        numero = float(entrada)
        return numero

     except ValueError:
        print("Digite apenas números válidos!")

          
      

def menu():
    print (" NEXCALC Calculadora CLI v1.0 ")
    print ("Seja bem-vindo à NexCalc! Sua calculadora simples, rápida e eficiente. Vamos começar?")

    nome = input("Qual seu nome?")
    print(f"Olá, {nome}! \n")

    
    while True: 

    
            #MOSTRA AS OPÇÕES
            print ("[1] Adição")
            print ("[2] Subtração")
            print ("[3] Multiplicação")
            print ("[4] Divisão")
            print ("[0] Sair \n")

            opcao= input ("Qual operação você deseja realizar?\n Digite uma opção: " )

            if opcao == "1":
                #Adição
                print ("Você escolheu ADIÇÃO! Vamos somar dois números.")
                
                numero1 = ler_numero()
                numero2 = ler_numero()
                    
                resultado = adicionar(numero1, numero2)
                print (f"{nome} o resultado é: {resultado}") 


            elif opcao == "2":
                # Subtração

                print ("Você escolheu SUBTRAÇÃO! Vamos subtrair dois números.")
                numero1 = ler_numero()
                numero2 = ler_numero()
                
                resultado = subtrair(numero1, numero2)
                print (f"{nome} o resultado é: {resultado}") 
        

            elif opcao == "3":
                # Multiplicção  
                print ("Você escolheu MULTIPLICAÇÃO! Vamos multiplicar dois números.")
                numero1 = ler_numero()
                numero2 = ler_numero()
                
                resultado = multiplicar(numero1, numero2)
                print (f"{nome} o resultado é: {resultado}") 


            elif opcao == "4":
                # Divisão  

                print ("Você escolheu DIVISÃO! Vamos dividir dois números.")
                numero1 = ler_numero()
                numero2 = ler_numero()

                resultado = dividir(numero1, numero2)
                if resultado is not None:
                    print(f"{nome}, o resultado é: {resultado}")


            elif opcao == "0":
                print("Obrigado por usar a NexCalc!")

                break

            else:
                print("Opção inválida! Tente novamente.")

menu()