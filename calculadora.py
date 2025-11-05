while True:
    try:
        numero1 = float(input("Digite o primeiro número: "))
        numero2 = float(input("Digite o segundo número: "))
        operacao = input("Digite a operação (+, -, *, /): ")
        
        if operacao not in ['+', '-', '*', '/']:
            print("Operação inválida! Use +, -, * ou /")
            continue
        
        if operacao == '+':
            resultado = numero1 + numero2
        elif operacao == '-':
            resultado = numero1 - numero2
        elif operacao == '*':
            resultado = numero1 * numero2
        elif operacao == '/':
            if numero2 == 0:
                print("Erro: Divisão por zero não é permitida!")
                continue
            resultado = numero1 / numero2
        
        print(f"Resultado: {resultado}")
        break
        
    except ValueError:
        print("Erro: Entrada inválida! Digite apenas números.")
