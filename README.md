# Árvore Binária de Busca

Aplicação interativa para visualização e manipulação de Árvores Binárias de Busca com balanceamento automático.

## O que é?

Este projeto implementa uma **Árvore Binária de Busca (ABB)** com interface gráfica interativa. Permite:

- Criar árvores a partir de listas de números
- Visualizar a estrutura da árvore graficamente
- Buscar elementos usando busca binária
- Inserir novos elementos
- Remover elementos
- **Rebalanceamento automático** após inserções e remoções

## Tecnologias

- **Python 3.x**
- **Streamlit** - Interface interativa
- **NetworkX** - Estrutura de grafos
- **Matplotlib** - Visualização gráfica

## Estrutura do Projeto

```
projeto_arvore_binaria/
├── app.py              # Aplicação principal Streamlit
├── arvore.py           # Classe da Árvore Binária
├── visualizacao.py     # Funções de plotagem
├── requirements.txt    # Dependências
└── README.md          # Este arquivo
```

## Como Rodar

### 1. Instalar dependências

```bash
pip install -r requirements.txt
```

### 2. Executar a aplicação

```bash
streamlit run app.py
```

### 3. Acessar no navegador

A aplicação abrirá automaticamente em:
```
http://localhost:8501
```

## Como Usar

1. **Criar Árvore**: No menu lateral, digite os números separados por vírgula ou espaço e clique em "Criar Árvore"
   - Exemplo: `15, 10, 20, 8, 12, 17, 25`

2. **Buscar**: Selecione "Buscar", digite o valor e clique em "Executar Buscar"
   - Retorna a posição do elemento na lista ordenada

3. **Inserir**: Selecione "Inserir", digite o valor e clique em "Executar Inserir"
   - A árvore é automaticamente rebalanceada

4. **Remover**: Selecione "Remover", digite o valor e clique em "Executar Remover"
   - A árvore é automaticamente rebalanceada

5. **Rebalancear**: Clique em "Rebalancear Árvore" para forçar o rebalanceamento

## Conceitos Implementados

- **Árvore Binária de Busca**: Estrutura onde cada nó tem no máximo dois filhos, com valores menores à esquerda e maiores à direita
- **Busca Binária**: Algoritmo eficiente de busca em O(log n)
- **Balanceamento**: Reorganização da árvore para manter altura mínima e melhor desempenho
- **Travessia Em Ordem**: Percorre a árvore retornando elementos ordenados

## Observações

- A árvore aceita apenas números inteiros
- Não permite valores duplicados
- O rebalanceamento garante uma árvore mais eficiente após operações

