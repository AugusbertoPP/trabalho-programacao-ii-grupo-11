# EXERCÍCIO 1 — VALIDAÇÃO COMPLETA DE CALENDÁRIO
# Trabalho de Programação II | Grupo 11
# Linguagem simples e natural, em português de Angola.

print("--- VALIDAÇÃO DE DATA ---")

try:
    dia = int(input("Introduza o dia: "))
    mes = int(input("Introduza o mês: "))
    ano = int(input("Introduza o ano: "))
except ValueError:
    print("Entrada inválida. Introduza números inteiros.")
else:
    if ano <= 0:
        print("Data inválida: o ano deve ser maior que zero.")
    elif mes < 1 or mes > 12:
        print("Data inválida: o mês deve estar entre 1 e 12.")
    else:
        # Verificar se o ano é bissexto.
        if (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0:
            dias_fevereiro = 29
        else:
            dias_fevereiro = 28

        if mes == 2:
            limite = dias_fevereiro
        elif mes in (4, 6, 9, 11):
            limite = 30
        else:
            limite = 31

        if 1 <= dia <= limite:
            print("A data introduzida é válida.")
        else:
            print("Data inválida: o dia não existe no mês indicado.")
