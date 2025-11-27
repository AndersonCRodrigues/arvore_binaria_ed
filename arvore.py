class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None


class ArvoreBinaria:
    def __init__(self):
        self.raiz = None

    def inserir(self, valor):
        if self.raiz is None:
            self.raiz = No(valor)
        else:
            self._inserir_recursivo(self.raiz, valor)

    def _inserir_recursivo(self, no_atual, valor):
        if valor < no_atual.valor:
            if no_atual.esquerda is None:
                no_atual.esquerda = No(valor)
            else:
                self._inserir_recursivo(no_atual.esquerda, valor)
        else:
            if no_atual.direita is None:
                no_atual.direita = No(valor)
            else:
                self._inserir_recursivo(no_atual.direita, valor)

    def remover(self, valor):
        self.raiz = self._remover_recursivo(self.raiz, valor)

    def _remover_recursivo(self, no_atual, valor):
        if no_atual is None:
            return None

        if valor < no_atual.valor:
            no_atual.esquerda = self._remover_recursivo(no_atual.esquerda, valor)
        elif valor > no_atual.valor:
            no_atual.direita = self._remover_recursivo(no_atual.direita, valor)
        else:
            if no_atual.esquerda is None:
                return no_atual.direita
            elif no_atual.direita is None:
                return no_atual.esquerda

            min_maior = self._encontrar_minimo(no_atual.direita)
            no_atual.valor = min_maior.valor
            no_atual.direita = self._remover_recursivo(
                no_atual.direita, min_maior.valor
            )

        return no_atual

    def _encontrar_minimo(self, no):
        while no.esquerda is not None:
            no = no.esquerda
        return no

    def buscar(self, valor):
        return self._buscar_recursivo(self.raiz, valor)

    def _buscar_recursivo(self, no_atual, valor):
        if no_atual is None:
            return False
        if no_atual.valor == valor:
            return True
        elif valor < no_atual.valor:
            return self._buscar_recursivo(no_atual.esquerda, valor)
        else:
            return self._buscar_recursivo(no_atual.direita, valor)

    def em_ordem(self):
        elementos = []
        self._em_ordem_recursivo(self.raiz, elementos)
        return elementos

    def _em_ordem_recursivo(self, no_atual, elementos):
        if no_atual is not None:
            self._em_ordem_recursivo(no_atual.esquerda, elementos)
            elementos.append(no_atual.valor)
            self._em_ordem_recursivo(no_atual.direita, elementos)

    def reconstruir_balanceada(self, valores):
        valores_ordenados = sorted(valores)
        self.raiz = self._construir_balanceada(valores_ordenados)

    def _construir_balanceada(self, valores):
        if not valores:
            return None

        meio = len(valores) // 2
        no = No(valores[meio])
        no.esquerda = self._construir_balanceada(valores[:meio])
        no.direita = self._construir_balanceada(valores[meio + 1 :])
        return no
