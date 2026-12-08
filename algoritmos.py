from typing import Optional
from estructuras import Paquete


def merge_sort_por_prioridad(paquetes: list[Paquete]) -> list[Paquete]:
    if len(paquetes) <= 1:
        return paquetes[:]

    medio = len(paquetes) // 2
    izquierda = merge_sort_por_prioridad(paquetes[:medio])
    derecha = merge_sort_por_prioridad(paquetes[medio:])
    return _mezclar(izquierda, derecha)


def _mezclar(izq: list[Paquete], der: list[Paquete]) -> list[Paquete]:
    resultado: list[Paquete] = []
    i = j = 0

    while i < len(izq) and j < len(der):
        if izq[i].prioridad <= der[j].prioridad:
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1

    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado


def busqueda_binaria_prioridad(ordenada: list[Paquete], prioridad_objetivo: int) -> Optional[Paquete]:
    inicio = 0
    fin = len(ordenada) - 1

    while inicio <= fin:
        medio = (inicio + fin) // 2
        actual = ordenada[medio]
        if actual.prioridad == prioridad_objetivo:
            return actual
        if actual.prioridad < prioridad_objetivo:
            inicio = medio + 1
        else:
            fin = medio - 1

    return None