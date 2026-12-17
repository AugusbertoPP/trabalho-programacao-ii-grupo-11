# EXERCÍCIO 21 — CÁLCULO DO DÍGITO VERIFICADOR E VALIDAÇÃO
# Trabalho de Programação II | Grupo 11
# Requer Python 3.10 ou superior (match-case).

print("--- VALIDAÇÃO DO NÚMERO DE IDENTIFICAÇÃO ---")

numero = input("Introduza o número de identificação: ").strip()

if not numero.isdigit():
    print("Erro: o número deve conter apenas algarismos.")
elif len(numero) != 9:
    print("Erro: o número deve ter exactamente 9 dígitos.")
else:
    prefixo = numero[:2]

    # Prefixos definidos no enunciado do trabalho.
    match prefixo:
        case "10":
            tipo = "NIF"
        case "30":
            tipo = "Bilhete de Identidade"
        case _:
            tipo = None

    if tipo is None:
        print("Erro: não foi possível reconhecer o prefixo.")
    else:
        print("Tipo de identificação:", tipo)

        # Aplicar os pesos de 2 a 9 aos primeiros oito dígitos.
        soma = sum(int(numero[i]) * (i + 2) for i in range(8))
        digito_calculado = soma % 10
        digito_informado = int(numero[8])

        if digito_calculado == digito_informado:
            print("Resultado: número válido!")
        else:
            print("Resultado: número inválido. O dígito verificador não corresponde.")
