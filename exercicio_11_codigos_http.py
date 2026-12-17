# EXERCÍCIO 11 — INTERPRETADOR DE CÓDIGOS DE ESTADO HTTP
# Trabalho de Programação II | Grupo 11
# Requer Python 3.10 ou superior (match-case).

print("--- INTERPRETADOR DE CÓDIGOS HTTP ---")

try:
    codigo = int(input("Introduza o código HTTP: "))
except ValueError:
    print("Código inválido. Introduza um número inteiro.")
else:
    match codigo:
        case 200:
            print("Sucesso: o pedido foi tratado correctamente.")
        case 301:
            print("Redireccionamento permanente.")
        case 403:
            print("Acesso proibido: não tem autorização.")
        case 404:
            print("Recurso não encontrado.")
        case 500:
            print("Erro interno do servidor.")
        case 503:
            print("Serviço temporariamente indisponível.")
        case n if 100 <= n <= 199:
            print("1xx - Resposta informativa.")
        case n if 200 <= n <= 299:
            print("2xx - Resposta de sucesso.")
        case n if 300 <= n <= 399:
            print("3xx - Redireccionamento.")
        case n if 400 <= n <= 499:
            print("4xx - Erro do lado do cliente.")
        case n if 500 <= n <= 599:
            print("5xx - Erro do lado do servidor.")
        case _:
            print("Código HTTP inválido.")
