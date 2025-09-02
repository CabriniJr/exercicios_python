
""" Exercício 1 - retorna o valor de Chars em uma String"""
def numChars(palavra):
    return len(palavra)

""" Exercício 2 - retorna a string em maiusculo"""

def upperStr(p : str) -> str:
    return p.upper()
""" Exercício 3 - retorna o valor de vogais em uma string"""

def vogais(p :str) ->int:
    i = 0
    for ch in p.lower():
        if(ch == "a" or ch == "e" or ch == "i" or ch == "o" or ch == "u"):
            i += 1
    return i

"""Exercício 4 - Lista de palavras """
def strList(p: str) -> list:
    lista = p.split(' ')
    return lista

"""Exercício 5 - Quantidade de palavras """
def countStr(p:str) -> int:
    lista = strList(p)
    return lista.count

"""Exercício 6 - Remover espaços em brancos"""
def rmBlank(p:str) -> str:
    a = ""
    lista = strList(p)
    for i in range(len(lista)):
        a += lista[i]
    return a

"""Exercício 7 - 8 - Preencher uma lista e retorn maior numero, menor , média"""
"""Métódo min/ max / avarage meus"""
def min(nums : list):
    menorNum = nums[0]
    for i in range(len(nums)):
        if(menorNum > nums[i]):
            menorNum = nums[i]
    return menorNum

def max(nums : list):
    maiorNum = nums[0]
    for i in range(len(nums)):
        if(maiorNum < nums[i]):
            maiorNum = nums[i]
    return maiorNum

def avg(nums : list) ->float :
    return sum(nums)/float(len(nums))

def numsPares(nums:list) ->int:
    pares = 0
    for i in range(len(nums)):
        if(nums[i]%2 == 0):
            pares += 1
    return pares 

def sumImpares(nums : list):
    numsImpares = []
    for i in range(len(nums)):
        if(nums[i]%2 != 0){
            numsImpares.append(nums[i])
        }
    return sum(numsImpares)

def minMaxAvarage():
    nums = []
    for i in range(10):
        nums.append(int(input(f"Num {i+1}: ")))
    print(f"Mínimo: {min(nums)}\nMáximo: {max(nums)}\n Média: {avg(nums):2}")
    print(f"Numeros pares: {numsPares(nums)}\nSomatório dos número impares {sumImpares(nums)}")




