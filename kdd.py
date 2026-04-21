import time as time

class KDD:
    def __init__(self, arquivo_origem):
        self.arquivo_origem = arquivo_origem
        self.palavras = list()

    def carregar_dados(self):
        with open(self.arquivo_origem, 'r') as f:
            for linha in f:
                self.palavras.extend(linha.split())
            
    def bubble_sort(self, lista):
        n = len(lista)
        for i in range(n):
            for j in range(0, n - i - 1):
                if lista[j].lower() > lista[j + 1].lower():
                    lista[j], lista[j + 1] = lista[j + 1], lista[j]
        return lista
    
    def executar(self):
        self.carregar_dados()

        inicio = time.time()
        self.bubble_sort(self.palavras.copy())
        fim = time.time()
        print(f"Tempo bubble Sort: {fim - inicio:.6f} segundos")

        inicio = time.time()
        ordenado_nativo = sorted(self.palavras)
        fim = time.time()
        print(f"Tempo Nativo (Timsort): {fim - inicio:.6f} segundos")

        with open("palavras_ordenadas.txt", "w") as f:
            for p in ordenado_nativo:
                f.write(p + "\n")

if __name__ == "__main__":
    projeto = KDD("loremipsum.txt")
    projeto.executar()