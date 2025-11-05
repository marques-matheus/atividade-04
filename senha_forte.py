while True:
    senha = input("Digite uma senha (ou 'sair' para encerrar): ")
    
    if senha.lower() == 'sair':
        print("Programa encerrado.")
        break
    
    if len(senha) < 8:
        print("Senha fraca! A senha deve ter pelo menos 8 caracteres.")
        continue
    
    tem_numero = False
    for caractere in senha:
        if caractere.isdigit():
            tem_numero = True
            break
    
    if not tem_numero:
        print("Senha fraca! A senha deve conter pelo menos um número.")
        continue
    
    print("Senha forte! Senha aceita.")
    break
