notas = []

while True:
    entrada = input("Digite uma nota (0 a 10) ou 'fim' para encerrar: ")
    
    if entrada.lower() == 'fim':
        break
    
    try:
        nota = float(entrada)
        
        if nota < 0 or nota > 10:
            print("Nota inválida! Digite uma nota entre 0 e 10.")
            continue
        
        notas.append(nota)
        
    except ValueError:
        print("Entrada inválida! Digite um número ou 'fim'.")

if len(notas) > 0:
    media = sum(notas) / len(notas)
    print(f"Média da turma: {media:.2f}")
else:
    print("Nenhuma nota foi registrada.")
