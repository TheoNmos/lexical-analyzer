class AutomatoFinitoDeterministico:
    """AFD generico baseado em matriz de transicao."""

    def __init__(
        self,
        alfabeto,
        matriz_transicao,
        estado_inicial,
        estados_finais,
        estado_erro,
    ):
        self.alfabeto = list(alfabeto)
        self.indices = {simbolo: indice for indice, simbolo in enumerate(self.alfabeto)}
        self.matriz_transicao = matriz_transicao
        self.estado_inicial = estado_inicial
        self.estados_finais = list(estados_finais)
        self.estado_erro = estado_erro

    def proximo_estado(self, estado_atual, simbolo):
        indice = self.indices.get(simbolo)

        if indice is None:
            return self.estado_erro

        return self.matriz_transicao[estado_atual][indice]

    def reconhece(self, sentenca):
        estado_atual = self.estado_inicial

        for simbolo in sentenca:
            estado_atual = self.proximo_estado(estado_atual, simbolo)

        return self.estados_finais[estado_atual] == 1
