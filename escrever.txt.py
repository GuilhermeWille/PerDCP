class EscritorArquivo:
    def __init__(self, nome_arquivo):
        self.nome_arquivo = nome_arquivo
        self.linhas = list()

    def preaparar_dados(self):
        self.linhas.append("Primeira frase do glossário\n")
        self.linhas.append("Segunda frase de teste.\n")
        self.linhas.append("Engenharia de Software - Python.\n")

    def executar(self):
        self.preaparar_dados()
        with open(self.nome_arquivo, 'w') as arquivo:
            arquivo.writelines(self.linhas)
        print(f"arquivo '{self.nome_arquivo}' criado!")

if __name__ == "__main__":
    projeto = EscritorArquivo("texto.txt")
    projeto.executar()