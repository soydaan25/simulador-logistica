from algoritmos import busqueda_binaria_prioridad, merge_sort_por_prioridad
from estructuras import ArbolBusquedaBST, ColaFIFO, Paquete


def mostrar_paquete(p: Paquete) -> None:
    print(f"  [ID: {p.id_paquete}] Destino: {p.destino} | Prioridad: {p.prioridad}")


def ejecutar_simulador() -> None:
    cola = ColaFIFO()
    arbol = ArbolBusquedaBST()

    while True:
        print("\n=== SIMULADOR DE DESPACHO DE PAQUETES ===")
        print("1. Registrar paquete (agrega a Cola FIFO y Árbol BST)")
        print("2. Despachar siguiente paquete (atender frente de Cola FIFO)")
        print("3. Ver paquetes ordenados por prioridad (Merge Sort)")
        print("4. Buscar paquete por ID (Árbol BST)")
        print("5. Buscar paquete por prioridad en lista ordenada (Búsqueda Binaria)")
        print("6. Salir")

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            try:
                id_p = int(input("ID numérico del paquete: "))
                destino = input("Destino: ").strip()
                prioridad = int(input("Prioridad (1 = urgente, 2 = media, 3 = baja): "))
                paquete = Paquete(id_p, destino, prioridad)

                if not arbol.insertar(paquete):
                    print("Ya existe un paquete con ese ID. Usa otro ID.")
                    continue
                cola.encolar(paquete)
                print("Paquete registrado en la cola y en el árbol.")
            except ValueError:
                print("Entrada inválida: el ID y la prioridad deben ser números enteros.")

        elif opcion == "2":
            atendido = cola.desencolar()
            if atendido is None:
                print("No hay paquetes pendientes en la cola.")
            else:
                print("Paquete despachado:")
                mostrar_paquete(atendido)

        elif opcion == "3":
            pendientes = cola.listar()
            if not pendientes:
                print("No hay paquetes para ordenar.")
            else:
                ordenados = merge_sort_por_prioridad(pendientes)
                print("Paquetes ordenados por prioridad:")
                for p in ordenados:
                    mostrar_paquete(p)

        elif opcion == "4":
            try:
                id_buscado = int(input("Ingresa el ID a buscar: "))
                encontrado = arbol.buscar_por_id(id_buscado)
                if encontrado:
                    print("Paquete encontrado en BST:")
                    mostrar_paquete(encontrado)
                else:
                    print("No se encontró ningún paquete con ese ID.")
            except ValueError:
                print("Ingresa un número entero válido.")

        elif opcion == "5":
            pendientes = cola.listar()
            if not pendientes:
                print("No hay paquetes registrados.")
                continue
            try:
                prio_buscada = int(input("Ingresa la prioridad a buscar: "))
                ordenada = merge_sort_por_prioridad(pendientes)
                encontrado = busqueda_binaria_prioridad(ordenada, prio_buscada)
                if encontrado:
                    print("Coincidencia encontrada mediante búsqueda binaria:")
                    mostrar_paquete(encontrado)
                else:
                    print("No existe un paquete con esa prioridad.")
            except ValueError:
                print("Ingresa un número entero válido.")

        elif opcion == "6":
            print("Saliendo del simulador.")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    ejecutar_simulador()