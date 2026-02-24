def mostrar(n):
    # Caso base
    if n == 0:
        return
    
    # Llamada recursiva
    mostrar(n - 1)
    
    # Mostrar numero
    print(n)


# Programa principal
n = int(input("Ingrese un numero: "))
mostrar(n)