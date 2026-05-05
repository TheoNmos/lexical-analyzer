from automato import AutomatoFinitoDeterministico

ALFABETO = ["a", "b", "c", "d", "e"]
OPERADORES_ARITMETICOS = {"+", "-", "*", "/"}

ESTADO_INICIAL = 0
ESTADO_ERRO = 10

# Vetor de estados finais:
# 0 = estado nao final
# 1 = estado final
ESTADOS_FINAIS = [0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0]

# Colunas da matriz: a, b, c, d, e
MATRIZ_TRANSICAO = [
    [1, 10, 5, 6, 10],
    [10, 2, 10, 10, 10],
    [3, 10, 10, 10, 10],
    [10, 0, 10, 10, 10],
    [10, 10, 5, 6, 10],
    [10, 10, 4, 7, 10],
    [10, 10, 10, 10, 9],
    [10, 10, 10, 10, 8],
    [10, 10, 10, 6, 10],
    [10, 10, 10, 7, 10],
    [10, 10, 10, 10, 10],
]

# Criando o automato da linguagem definida pela matriz de transição
AUTOMATO_LINGUAGEM = AutomatoFinitoDeterministico(
    alfabeto=ALFABETO,
    matriz_transicao=MATRIZ_TRANSICAO,
    estado_inicial=ESTADO_INICIAL,
    estados_finais=ESTADOS_FINAIS,
    estado_erro=ESTADO_ERRO,
)


def eh_caractere_controle(caractere):
    return caractere.isspace()


def classificar_token(token):
    if token[0] in ALFABETO:
        if AUTOMATO_LINGUAGEM.reconhece(token):
            return f"sentença válida:   {token}"

        return f"ERRO: sentença inválida:   {token}"

    return f"ERRO: símbolo(s) inválido(s): {token}"


def analisar_entrada(texto):
    saida = []
    token_atual = []

    for caractere in texto:
        if eh_caractere_controle(caractere):
            if token_atual:
                saida.append(classificar_token("".join(token_atual)))
                token_atual = []
            continue

        if caractere in OPERADORES_ARITMETICOS:
            if token_atual:
                saida.append(classificar_token("".join(token_atual)))
                token_atual = []

            saida.append(f"operador aritmético:   {caractere}")
            continue

        token_atual.append(caractere)

    if token_atual:
        saida.append(classificar_token("".join(token_atual)))

    return saida
