from dataclasses import dataclass
from typing import Optional


@dataclass
class Paquete:
    id_paquete: int
    destino: str
    prioridad: int


class NodoCola:
    def __init__(self, paquete: Paquete):
        self.paquete = paquete
        self.siguiente: Optional["NodoCola"] = None


class ColaFIFO:
    def __init__(self):
        self.frente: Optional[NodoCola] = None
        self.final: Optional[NodoCola] = None
        self.tamano: int = 0

    def encolar(self, paquete: Paquete) -> None:
        nuevo = NodoCola(paquete)
        if self.final is None:
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo
        self.tamano += 1

    def desencolar(self) -> Optional[Paquete]:
        if self.frente is None:
            return None
        atendido = self.frente.paquete
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        self.tamano -= 1
        return atendido

    def listar(self) -> list[Paquete]:
        elementos: list[Paquete] = []
        actual = self.frente
        while actual is not None:
            elementos.append(actual.paquete)
            actual = actual.siguiente
        return elementos


class NodoBST:
    def __init__(self, paquete: Paquete):
        self.paquete = paquete
        self.izquierda: Optional["NodoBST"] = None
        self.derecha: Optional["NodoBST"] = None


class ArbolBusquedaBST:
    def __init__(self):
        self.raiz: Optional[NodoBST] = None

    def insertar(self, paquete: Paquete) -> bool:
        if self.raiz is None:
            self.raiz = NodoBST(paquete)
            return True
        return self._insertar_rec(self.raiz, paquete)

    def _insertar_rec(self, actual: NodoBST, paquete: Paquete) -> bool:
        if paquete.id_paquete < actual.paquete.id_paquete:
            if actual.izquierda is None:
                actual.izquierda = NodoBST(paquete)
                return True
            return self._insertar_rec(actual.izquierda, paquete)
        if paquete.id_paquete > actual.paquete.id_paquete:
            if actual.derecha is None:
                actual.derecha = NodoBST(paquete)
                return True
            return self._insertar_rec(actual.derecha, paquete)
        return False

    def buscar_por_id(self, id_buscado: int) -> Optional[Paquete]:
        actual = self.raiz
        while actual is not None:
            if id_buscado == actual.paquete.id_paquete:
                return actual.paquete
            if id_buscado < actual.paquete.id_paquete:
                actual = actual.izquierda
            else:
                actual = actual.derecha
        return None