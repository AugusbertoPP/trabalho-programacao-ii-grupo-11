# EXERCÍCIO 16 — CONVERSOR DE UNIDADES DE ENGENHARIA
# Trabalho de Programação II | Grupo 11
# Requer Python 3.10 ou superior (match-case).

print("--- CONVERSOR DE UNIDADES ---")

try:
    valor = float(input("Introduza o valor que pretende converter: "))
except ValueError:
    print("Valor inválido. Introduza um número.")
else:
    origem = input("Unidade de origem (W, kW, HP, Pa, bar, psi, MB, GB, TB): ").strip()
    destino = input("Unidade de destino (W, kW, HP, Pa, bar, psi, MB, GB, TB): ").strip()
    dados = (valor, origem, destino)

    match dados:
        # Potência
        case (v, "W", "kW"): resultado, unidade = v / 1000, "kW"
        case (v, "W", "HP"): resultado, unidade = v / 745.7, "HP"
        case (v, "kW", "W"): resultado, unidade = v * 1000, "W"
        case (v, "kW", "HP"): resultado, unidade = v * 1000 / 745.7, "HP"
        case (v, "HP", "W"): resultado, unidade = v * 745.7, "W"
        case (v, "HP", "kW"): resultado, unidade = v * 745.7 / 1000, "kW"

        # Pressão
        case (v, "Pa", "bar"): resultado, unidade = v / 100000, "bar"
        case (v, "Pa", "psi"): resultado, unidade = v / 6894.757, "psi"
        case (v, "bar", "Pa"): resultado, unidade = v * 100000, "Pa"
        case (v, "bar", "psi"): resultado, unidade = v * 100000 / 6894.757, "psi"
        case (v, "psi", "Pa"): resultado, unidade = v * 6894.757, "Pa"
        case (v, "psi", "bar"): resultado, unidade = v * 6894.757 / 100000, "bar"

        # Armazenamento de dados, usando as equivalências do enunciado
        case (v, "MB", "GB"): resultado, unidade = v / 1000, "GB"
        case (v, "MB", "TB"): resultado, unidade = v / 1000000, "TB"
        case (v, "GB", "MB"): resultado, unidade = v * 1000, "MB"
        case (v, "GB", "TB"): resultado, unidade = v / 1000, "TB"
        case (v, "TB", "MB"): resultado, unidade = v * 1000000, "MB"
        case (v, "TB", "GB"): resultado, unidade = v * 1000, "GB"

        case (v, u1, u2) if u1 == u2 and u1 in (
            "W", "kW", "HP", "Pa", "bar", "psi", "MB", "GB", "TB"
        ):
            resultado, unidade = v, u2
        case _:
            resultado, unidade = None, None

    if resultado is None:
        print("Não foi possível converter. Verifique se as unidades são válidas e compatíveis.")
    else:
        print(f"Resultado: {resultado:.6g} {unidade}")
