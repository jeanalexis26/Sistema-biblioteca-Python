class Livro:
    def __init__(self, titulo, autor, ano, categoria):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.categoria = categoria

    def __str__(self):
        return (f"Título: {self.titulo} | "
                f"Autor: {self.autor} | "
                f"Ano: {self.ano} | "
                f"Categoria: {self.categoria}")
