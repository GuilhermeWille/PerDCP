import random

class Ordenador:
    def __init__(self):
        self.numeros = [random.randint(0, 100) for _ in range(15)]
        
        self.nome = "Arthur Morgan"
        self.data_nascimento = "1863-06-22"
        self.cpf = "987.654.321-11"
        self.rg = "99.888.777-X"
        self.strings = [self.nome, self.data_nascimento, self.cpf, self.rg]

    def ordenar_numeros(self):
        print(f"Original: {self.numeros}")
        self.numeros.sort()
        print(f"Crescente: {self.numeros}")
        self.numeros.sort(key=None, reverse=True)
        print(f"Decrescente: {self.numeros}")

    def ordenar_strings(self):
        print(f"\nOriginal Strings: {self.strings}")
        self.strings.sort()
        print(f"Strings Crescente: {self.strings}")
        self.strings.sort(key=None, reverse=True)
        print(f"Strings Decrescente: {self.strings}")

if __name__ == "__main__":
    projeto = Ordenador()
    projeto.ordenar_numeros()
    projeto.ordenar_strings()