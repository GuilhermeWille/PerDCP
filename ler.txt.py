class LeitorArquivo:
    def __init__(self, nome_arquivo):
        self.nome_arquivo = nome_arquivo

    def executar(self):
        arquivo = open(self.nome_arquivo, 'r')
        conteudo = arquivo.read()
        print(f"Conteudo: {conteudo}")
        arquivo.close()

        with open(self.nome_arquivo, 'r') as arquivo:
            arquivo.seek(0)
            print("\nPrimeira linha:", arquivo.readline().strip())
            arquivo.seek(0)
            print("3 primeiros caracteres", arquivo.read(3))

if __name__ == "__main__":
    projeto = LeitorArquivo("loremipsum.txt")