    ##=================================================================##
    #               INICIO: APRESENTAÇÃO DA CALCULADORA                 #                  #
    #===================================================================#

    #1. ENTRADA DE DADOS       #
    #       ADIÇÃO             #

def adicionar(numero1, numero2):
        resultado = numero1 + numero2
        return resultado


    #        SUBTRAÇÃO         #

def subtrair(numero1, numero2):
        resultado = numero1 - numero2
        return resultado


    #       MULTIPLICAÇÃO       #

def multiplicar(numero1, numero2):
        resultado = numero1 * numero2
        return resultado

    #          DIVISÃO           #

def dividir(numero1, numero2):
        if numero2 == 0:
            print ("Não foi possivel realizar a divisão por favor verifique os numeros e tente novamente")
            return

        else:
         resultado = numero1 / numero2
         return resultado
        