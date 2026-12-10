# ============================================
# CALCULADORA - Versão Terminal
# Autor: [seu nome]
# ============================================

def mostrar_menu():
    print("\n=== CALCULADORA ===")
    print("1 - Somar (+)")
    print("2 - Subtrair (-)")
    print("3 - Multiplicar (*)")
    print("4 - Dividir (/)")
    print("0 - Sair")
    print("===================")

def calcular(a, b, operacao):
    if operacao == "+":
        return a + b
    elif operacao == "-":
        return a - b
    elif operacao == "*":
        return a * b
    elif operacao == "/":
        if b == 0:
            return "Erro: divisão por zero"
        return a / b

def main():
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "0":
            print("Até logo!")
            break

        mapa = {
            "1": "+",
            "2": "-",
            "3": "*",
            "4": "/",
        }

        if opcao not in mapa:
            print("Opção inválida!")
            continue

        a = float(input("Primeiro número: "))
        b = float(input("Segundo número: "))

        resultado = calcular(a, b, mapa[opcao])
        print(f"Resultado: {resultado}")

if __name__ == "__main__":
    main()