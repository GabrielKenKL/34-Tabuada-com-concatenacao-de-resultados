import os
#Declaração de variaveis
valor: int = 0
dir: str = ''
arq: str = ''

dir = '/tmp/exercicios/'
arq = '/ex34.txt'

def mult(vlr, tab):
    res = 0
    res = vlr * tab
    return res

def grava(c, rslt):
    global dir
    global arq
    tipo: str = ''
    enc: str = ''
    linha: str = ''
    arquivo: str = ''

    arquivo = dir + arq

    linha = str(rslt) + '\n'

    if (os.path.exists(dir) and os.path.isdir(dir)):
        tipo = 'w'
        enc = 'utf-8'
        if(os.path.exists(arquivo) and c > 0):
            tipo = 'a'
        with open(arquivo, tipo, encoding=enc) as file:
            file.write(linha)

def main():
    global valor
    contador: int = 0
    result: int = 0
    
    while True:
        try:
            valor = int(input("Digite um valor entre entre 1 e 10: "))
            if valor >= 1 and valor <= 10:
                while contador < 11:
                    contador = contador + 1
                    result = mult(valor, contador)
                    grava(contador, result)
                break
            else:
                print("Valor inválido")
        except ValueError:
            print("Por favor, digite apenas números.")

if __name__ == '__main__':
    main()