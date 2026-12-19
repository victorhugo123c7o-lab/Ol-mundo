print ("Meu primeiro programa em python que vou colocara no GitHub")
resposta = 0
nome = ""
try:
    resposta = int(input('Digite sua Idade:'))
    nome = input('Me diga o seu nome:')

    if resposta >= 18:
        print (f"Olá {nome} bem-vindo ao meu primeiro repositorio. ")
    else:
        print (f"Sinto muito {nome} Você um dia terá o prazer de testar meu codigo do repositoriokkkkk") 

except ValueError:
    print ("\n\nOh não você não digitou sua idade\nEsta tentando mentir para mim.\n\nTenho certeza que você é um robo saia daqui imediatemente!")


