
from livro import Livro

class Biblioteca:
    def __init__(self):
        self.livros = []

    def adicionar_livro(self, livro):
        self.livros.append(livro)

    def listar_livros(self):
        return sorted(self.livros, key=lambda livro: livro.titulo)

    def buscar_por_titulo(self, titulo):
        for livro in self.livros:
            if livro.titulo.lower() == titulo.lower():
                return livro
        return None

    def buscar_por_autor(self, autor):
        encontrados = []

        for livro in self.livros:
            if livro.autor.lower() == autor.lower():
                encontrados.append(livro)

        return encontrados

    def remover_livro(self, titulo):
        for livro in self.livros:
            if livro.titulo.lower() == titulo.lower():
                self.livros.remove(livro)
                return True

        return False
