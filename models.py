def validar_nome(nome: str, minimo: int = 3) -> str:
    if not isinstance(nome, str):
        raise TypeError("O nome precisa ser um texto.")
    nome_limpo = nome.strip()
    if len(nome_limpo) < minimo:
        raise ValueError(f"Nome inválido. Informe pelo menos {minimo} letras.")
    return nome_limpo

class Cliente:
    def __init__(self, nome: str, telefone: str):
        self.nome = validar_nome(nome)
        self.telefone = self.validar_telefone(telefone)

    def validar_telefone(self, telefone: str) -> str:
        digitos = ""
        if not isinstance(telefone, str):
            raise TypeError("Telefone Invalido")
        for caractere in telefone:
            if caractere.isdigit():
                digitos += caractere
        if len(digitos) not in (10, 11):
            raise ValueError("Telefone inválido. Informe 10 ou 11 digitos com o DDD.")
        return digitos
    
    def __str__(self) -> str:
        return f"Cliente: {self.nome} | Tel: {self.telefone}"


class Servico:
    def __init__(self, nome: str, preco: float, duracao_minutos: int):
        self.nome = validar_nome(nome)
        self.preco = self.validar_preco(preco)
        self.duracao_minutos = self.validar_duracao(duracao_minutos)

    def validar_preco(self, preco: float) -> float:
        if isinstance(preco, bool) or not isinstance(preco, (int, float)):
            raise TypeError("O preço precisa ser um número.")
        if preco <= 0:
            raise ValueError("O preço tem que ser maior que 0")
        return float(preco)

    def validar_duracao(self, duracao_minutos: int) -> int:
        if isinstance(duracao_minutos, bool) or not isinstance(duracao_minutos, (int)):
            raise TypeError("A duraçao precisa ser um número.")
        if duracao_minutos <= 0:
            raise ValueError("A duração tem que ser maior que 0")
        return duracao_minutos

    def __str__(self) -> str:
        preco_formatado = f"{self.preco:.2f}".replace(".", ",")
        return f"{self.nome} - R$ {preco_formatado} ({self.duracao_minutos} min)"