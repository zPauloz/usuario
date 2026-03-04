usuario_secreto = "usuario"
senha_correta = 1234
login = (input("qual o login"))
senha = int(input("qual sua senha"))
if login == usuario_secreto and senha == senha_correta:
 print('parabens voce acertou ')
else:
    print("voce errou")
    