# Función recursiva
def suma(lista, pi, pf):

    # Caso base
    if pi > pf:
        return 0

    # Suma recursiva
    return lista[pi] + suma(lista, pi + 1, pf)


# Programa principal

lista = []

# Pedir cantidad de números
n = int(input("Ingrese cantidad de números: "))

# Llenar lista
for i in range(n):

    numero = int(input("Ingrese número: "))

    lista.append(numero)

# Mostrar lista
print("Lista:", lista)

# Pedir posiciones
pi = int(input("Ingrese posición inicial: "))
pf = int(input("Ingrese posición final: "))

# Llamar función
resultado = suma(lista, pi, pf)

# Mostrar resultado
print("Resultado:", resultado)