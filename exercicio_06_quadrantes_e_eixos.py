# EXERCÍCIO 6 — ANÁLISE DE QUADRANTES E EIXOS
# Trabalho de Programação II | Grupo 11

print("--- POSIÇÃO DO PONTO NO PLANO CARTESIANO ---")

try:
    x = float(input("Introduza a coordenada x: "))
    y = float(input("Introduza a coordenada y: "))
    tolerancia = float(input("Introduza a tolerância (ε): "))
except ValueError:
    print("Entrada inválida. Utilize valores numéricos.")
else:
    if tolerancia <= 0:
        print("Tolerância inválida: deve ser maior que zero.")
    elif -tolerancia <= x <= tolerancia and -tolerancia <= y <= tolerancia:
        print("O ponto está na origem.")
    elif -tolerancia <= y <= tolerancia:
        print("O ponto está sobre o eixo X.")
    elif -tolerancia <= x <= tolerancia:
        print("O ponto está sobre o eixo Y.")
    elif x > 0 and y > 0:
        print("O ponto está no 1.º quadrante.")
    elif x < 0 and y > 0:
        print("O ponto está no 2.º quadrante.")
    elif x < 0 and y < 0:
        print("O ponto está no 3.º quadrante.")
    else:
        print("O ponto está no 4.º quadrante.")
