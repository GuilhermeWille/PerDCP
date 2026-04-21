import random as random

class SelectionSort:
    def __init__(self):
        self.array = [random.randint(0 , 100) for _ in range(15)]

    def ordenar(self):
        n = len(self.array)
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if self.array[min_idx] > self.array[j]:
                    min_idx = j

            self.array[i], self.array[min_idx] = self.array[min_idx], self.array[i]

    def executar(self):
        print(f"Original: {self.array}")
        self.ordenar()
        print(f"Ordenado (Selection Sort): {self.array}")

if __name__ == "__main__":
    projeto = SelectionSort()
    projeto.executar()