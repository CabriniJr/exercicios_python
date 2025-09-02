#Luigi Cabrini RM563552
#Rogério Arroyo RM563517

from sympy import false


def asterisco(times,texto):
    print("\n\n")
    print('*' * times)
    print('=' *  int(((times - len(texto))/2)), end='')
    print(texto,end='')
    print('=' * int(((times - len(texto))/2)))
    print('*' * times)

""" Campo de dados do usuário"""
userList = []
bike = []
vistorias = []
userCount = 1
userAdm = {"userName": "admin", "userEmail": "@.com", "userSenha" : "123"}
userList.append(userAdm)

termos = """
Você concorda com os termos da empresa
-Salvar e manipular seus dados
....
Clique para continuar...(y/n)

"""

userAtual = userCount
userNameAtual = ''
userEmailAtual = ''
userSenhaAtual = ''





logo = """
  ______                ____        _        
 |  ____|              |  _ \\      | |       
 | |__   __ _ ___ _   _| |_) |_   _| | _____ 
 |  __| / _` / __| | | |  _ <| | | | |/ / _ \\
 | |___| (_| \\__ \\ |_| | |_) | |_| |   <  __/
 |______\\__,_|___/\\__, |____/ \\__, |_|\\_\\___|
                   __/ |       __/ |         
                  |___/       |___/  
"""



def mainLoop():
    escolha = 1
    while(escolha != 0):
        #Código principal
        match(escolha):
            case 1:
                print(logo)
                asterisco(40, "Login")
                print("\n1. Cadrastro\n2. Login\n0. Sair")
                esc = choice(2)
                if esc == 0:
                    exit(0)
                else:
                    escolha = esc+100


            case 2:
                asterisco(40,"Menu Bikes")
                print("1. Cadastrar bike")
                print("2. Exibir bikes cadastradas")
                print("3. Alterar Bike")
                print("4. Exibir Relatório")
                print("5. Vistoria")
                print("6. Exibir status")
                print("7. Cancelar vistoria")
                print("0. Sair")
                opcao = input("Escolha uma opção: ")
                if opcao == "1":
                    cadastro_bike()
                elif opcao == "2":
                    exibir_bikes()
                elif opcao == '3':
                    alterar_bike()
                elif opcao == '4':
                    emitirRelatorio()
                elif opcao == '5':
                    vistoria()
                elif opcao == '6':
                    exibirVistoria()
                elif opcao == '7':
                    cancelarVistoria()
                elif opcao == "0":
                    print("Encerrando o programa. \n"
                          "Até logo!")
                    escolha = 1

                else:
                    print("Opção inválida. Tente novamente.")

            #Cadastro do usuario
            case 101:
                asterisco(40,"Cadastro")
                while(True):
                    userName = input("\nDigite seu nome (Nome e sobrenome)\n--> ")
                    if len(userName.split(" ")) < 2:
                        print("Digite um nome válido!")
                    else:
                        break
                while(True):
                    userEmail = input("Digite um email\n-->")
                    if userEmail.count('@') == 0 and userEmail.count(".com") == 0:
                        print("Digite um email válido!")
                    else:
                        break
                while(True):
                    userSenha = input("Digite uma senha forte\n(+8 Caractéres - Uma letra maiuscúla/minúscula - Numeros)\n--> ")
                    checkUpper = False
                    checkLower = False

                    checkSimbol = False
                    for i in range(len(userSenha)):
                        if userSenha[i].isupper():
                            checkUpper = True
                        elif userSenha[i].islower():
                            checkLower = True
                        elif userSenha[i].isalnum():
                            checkSimbol = True


                    if len(userSenha) < 8  or checkLower == False or checkUpper == False or checkSimbol == False :
                        print("Digite uma senha válida!")
                    else:
                        break
                print(termos)
                termoss = input()
                if termoss.lower() == 'y':
                    print("Você aceitou os termos")
                elif termoss.lower() == 'n':
                    print("Você negou os termos!")
                    escolha = 1
                else:
                    escolha = 1
                global userEmailAtual
                global userNameAtual
                userNameAtual = userName
                userEmailAtual = userEmail
                print(userNameAtual)
                user = {"userName": userName, "userEmail": userEmail, "userSenha" : userSenha}
                userList.append(user)
                escolha = 1
            #Login
            case 102:
                asterisco(40,"Login")
                find = True
                while(find):
                    nome = input("Digite o nome de usuario\n--> ")
                    for user in userList:
                        if user['userName'] == nome:
                            userNameAtual = nome
                            userAtual = userList.index(user)
                            print("Nome encontrado!")
                            find = False

                find = True
                while(find):
                    senha = input(f"Digite a senha de {userNameAtual}\n--> ")
                    for user in userList:
                        if user['userName'] == userNameAtual and user['userSenha'] == senha:
                            userSenhaAtual = senha
                            print("Login concluido com sucesso")
                            escolha = 2
                            find = False







def cadastro_bike():
    nome = input("Digite o modelo da sua bike\n-->  ")
    cor = input("Digite a cor da sua bike\n --> ")
    novaBike = {"nome": nome, "cor": cor}
    bike.append(novaBike)
    print(f"Bike '{nome}' cadastrada com sucesso!")
    return novaBike

def exibir_bikes():
    if len(bike) == 0:
        print("Nenhuma bike cadastrada até o momento.")
        return 1
    else:
        print("\n=== Lista de Bikes ===")
        contador = 1
        for b in bike:
            print(f"{contador}.\n Modelo: {b['nome']} - Cor: {b['cor']}")
            contador += 1
        return contador


def alterar_bike():

    """Altera os parâmetros das bicicletas cadastradas"""
    asterisco(40,"Alterar bike")
    print("Escolha a bike que voce quer alterar")
    numbikes = exibir_bikes()
    if numbikes != 1:
        esc = choice(numbikes)
        print("Digite o novo nome e cor")
        nome = input("Digite o modelo da sua bike\n-->  ")
        cor = input("Digite a cor da sua bike\n --> ")
        novaBike = {"nome": nome, "cor": cor}
        bike[esc-1] = novaBike


def emitirRelatorio():
    """Faz a emissão das bikes, usuario e vistorias atuais do user"""
    asterisco(40,"Relatório")
    print(f"Usuário :{userNameAtual}\nEmail: {userEmailAtual}")
    print("\n\nBikes registradas do usuário")
    exibir_bikes()
    exibirVistoria()


def vistoria():
    """Inicia um processo de vistoria entre as bicicletas atualmente cadastradas """
    asterisco(40, "Vistoria")
    print("Escolha a bike que voce quer fazer a vistoria")
    numbikes = exibir_bikes()
    if numbikes != 1:
        esc = choice(numbikes)
        v = (esc, bike[esc-1])
        vistorias.append(v)
        print("Está adicionado na vistoria")
    return



def exibirVistoria():
    """Exibe as vistorias atuas em processo"""
    asterisco(40,"Status")
    print(f"\n\nBicicleta em vistoria:")
    for i in range(len(vistorias)):
        print(f"{i+1}. {vistorias[i]}")


def cancelarVistoria():
    """Cancela a visotoria"""
    asterisco(40,"Cancelar vistoria")
    if len(vistorias) > 0:
        print("Digite o indice qual bike voce quer cancelar (numeros)")
        exibirVistoria()
        numbikes = len(vistorias)
        if numbikes >= 1:
            esc = choice(numbikes)
            print(f"{vistorias[esc - 1]} foi removida")
            vistorias.pop(esc-1)
    else:
        print("Nenhuma bike em vistoria")



def choice(num : int) -> int:
    """Função para retornar respostas válidas"""
    
    cho = int(input("--> "))
    if cho > num or cho < 0:
        print("Resposta inválida")
        choice(num)
    else:
        return cho


mainLoop()
        
