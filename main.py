from arbol import ArbolBMas

def menu():
    m = int(input("Ingrese el orden m del árbol B+: "))
    arbol = ArbolBMas(m)

    while True:
        print("\n--- Menú Árbol B+ ---")
        print("1. Insertar")
        print("2. Eliminar")
        print("3. Mostrar árbol")
        print("4. Salir")
        op = input("Seleccione una opción: ")

        if op == "1":
            k = int(input("Ingrese la clave a insertar: "))
            arbol.insertar(k, f"val{k}")
        elif op == "2":
            k = int(input("Ingrese la clave a eliminar: "))
            arbol.eliminar(k)
        elif op == "3":
            arbol.imprimir()
        elif op == "4":
            break
        else:
            print("Opción inválida")

if __name__ == "__main__":
    menu()
