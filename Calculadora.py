print("=== CALCULADORA PYTHON ===")

print("=== MEU ===")

while True:

    

    numero1 = int(input("Digite o primeiro número: "))
    operacao = input("Escolha (+, -, *, /) ou sair: ")

    numero2 = int(input("Digite o segunto número: "))

    if operacao == "+":
        print("Resultado:", numero1 + numero2)

    elif operacao == "-":
        print("Resultado:", numero1 - numero2)

    elif operacao == "*":
        print("Resultado:", numero1 * numero2)

    elif operacao == "/":
        if numero2 != 0:
            print("Resultado:", numero1 / numero2)
        else:
            print("Não pode dividir por zero!")

    elif operacao == "sair":
        print("Calculadora encerrada!")
        break

    else:
        print("Operação inválida!")
