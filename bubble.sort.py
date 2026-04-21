import random as random

class BubbleSort:
    def __init__(self):
            self.array = [random.randint(0, 100) for _ in range(15)]

    def ordernar(self, array):
            n = len(array)
            for i in range(n):
                for j in range(0, n - i - 1):
                      if array[j] > array[j + 1]:
                            array[j], array[j + 1] = array[j + 1], array[j]
            
            return array
    
    def executar(self):
          print(f"Original: {self.array}")

          resultado = self.ordernar(self.array)
          print(f"Ordenado (Bubble Sort): {resultado}")

if __name__ == "__main__":
    projeto = BubbleSort()
    projeto.executar()