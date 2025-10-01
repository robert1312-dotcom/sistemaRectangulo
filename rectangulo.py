print("robert hack")
print("Sistema Rectangulo")


base = float(input("Ingrese base: "))
altura = float(input("Ingrese altura: "))

area = base * altura/2
perimetro = 2*(base + altura)
print("Resultados:")
print("Área: ",area.__round__(2))
print("Perímetro: ",perimetro.__round__(2))
