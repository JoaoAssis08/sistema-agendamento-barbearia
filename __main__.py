from models import Cliente, Servico

def main():
    c1 = Cliente("João Silva", "(48) 29793-8394")
    print(c1)
    s1 = Servico("Combo Corte + Barba", 65.50, 50)
    print(s1)

if __name__ == "__main__":
    main()