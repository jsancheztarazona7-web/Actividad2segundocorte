
#Ejemplo 3: Nodo doble (lista doblemente enlazada)
class NodoDoble:
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None
        self.anterior = None

# Crear nodos
n1 = NodoDoble(1)
n2 = NodoDoble(2)
n3 = NodoDoble(3)

# Enlazar nodos (doble enlace)
n1.siguiente = n2
n2.anterior = n1

n2.siguiente = n3
n3.anterior = n2

# Recorrer hacia adelante
actual = n1
print("Recorrido hacia adelante:")
while actual:
    print(actual.valor)
    actual = actual.siguiente

# Recorrer hacia atrás
actual = n3
print("Recorrido hacia atrás:")
while actual:
    print(actual.valor)
    actual = actual.anterior
