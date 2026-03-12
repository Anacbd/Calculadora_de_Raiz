from raiz import raiz_generica


def main():
    print("=== Calculadora de Raiz Genérica ===")

    continuar = "s"

    while continuar == "s":
        try:
            entrada_x = input("\nDigite o número (x): ").strip()
            if entrada_x == "":
                print("Você precisa digitar um valor para x.")
                continue

            entrada_n = input("Digite o índice da raiz (n): ").strip()
            if entrada_n == "":
                print("Você precisa digitar um valor para n.")
                continue

            x = float(entrada_x)
            n = float(entrada_n)

            resultado = raiz_generica(x, n)
            print(f"Resultado: {resultado}")

        except ValueError:
            print("Digite apenas números válidos.")

        except Exception as e:
            print(f"Erro: {e}")

        continuar = input("\nDeseja calcular novamente? (s/n): ").strip().lower()

    print("Encerrando a calculadora...")


if __name__ == "__main__":
    main()