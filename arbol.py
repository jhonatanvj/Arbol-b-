from hoja import Hoja

class ArbolBMas:
    def __init__(self, orden):
        self.orden = orden
        self.raiz = Hoja(orden)

    def insertar(self, clave, valor=None):
        raiz = self.raiz
        if isinstance(raiz, Hoja):
            raiz.insertar(clave, valor)
            if raiz.esta_llena():
                nueva_hoja, separador = raiz.dividir()
                self.raiz = {
                    "claves": [separador],
                    "hijos": [raiz, nueva_hoja],
                    "es_hoja": False
                }
        else:
            self._insertar_interno(self.raiz, clave, valor)

    def _insertar_interno(self, nodo, clave, valor):
        claves = nodo["claves"]
        hijos = nodo["hijos"]

        i = 0
        while i < len(claves) and clave >= claves[i]:
            i += 1

        hijo = hijos[i]

        if isinstance(hijo, Hoja):
            hijo.insertar(clave, valor)
            if hijo.esta_llena():
                nueva_hoja, separador = hijo.dividir()
                claves.insert(i, separador)
                hijos.insert(i+1, nueva_hoja)
        else:
            self._insertar_interno(hijo, clave, valor)

        if len(claves) >= self.orden:
            self._dividir_interno(nodo)

    def _dividir_interno(self, nodo):
        n = len(nodo["claves"])
        mitad = n // 2
        if n % 2 == 0:
            mitad -= 1

        separador = nodo["claves"][mitad]

        derecho = {
            "claves": nodo["claves"][mitad+1:],
            "hijos": nodo["hijos"][mitad+1:],
            "es_hoja": False
        }

        nodo["claves"] = nodo["claves"][:mitad]
        nodo["hijos"] = nodo["hijos"][:mitad+1]

        if nodo == self.raiz:
            self.raiz = {
                "claves": [separador],
                "hijos": [nodo, derecho],
                "es_hoja": False
            }
            return

    def eliminar(self, clave):
        if isinstance(self.raiz, Hoja):
            self.raiz.eliminar(clave)
            return
        self._eliminar_interno(self.raiz, clave)

        
        if not self.raiz["es_hoja"] and len(self.raiz["hijos"]) == 1:
            self.raiz = self.raiz["hijos"][0]

    def _eliminar_interno(self, nodo, clave):
        claves = nodo["claves"]
        hijos = nodo["hijos"]

        i = 0
        while i < len(claves) and clave >= claves[i]:
            i += 1

        hijo = hijos[i]

        if isinstance(hijo, Hoja):
            hijo.eliminar(clave)
            if len(hijo.claves) < (self.orden // 2):
                self._balancear(nodo, i)
        else:
            self._eliminar_interno(hijo, clave)

    def _balancear(self, nodo, i):
        
        hijos = nodo["hijos"]
        claves = nodo["claves"]

        hijo = hijos[i]

        
        if i > 0 and isinstance(hijos[i-1], Hoja) and len(hijos[i-1].claves) > (self.orden // 2):
            prestado = hijos[i-1].claves.pop(-1)
            hijo.claves.insert(0, prestado)
            claves[i-1] = hijo.claves[0]
            return

        
        if i < len(hijos)-1 and isinstance(hijos[i+1], Hoja) and len(hijos[i+1].claves) > (self.orden // 2):
            prestado = hijos[i+1].claves.pop(0)
            hijo.claves.append(prestado)
            claves[i] = hijos[i+1].claves[0]
            return

        
        if i > 0:
            izquierdo = hijos[i-1]
            izquierdo.claves.extend(hijo.claves)
            izquierdo.siguiente = hijo.siguiente
            hijos.pop(i)
            claves.pop(i-1)
        elif i < len(hijos)-1:
            derecho = hijos[i+1]
            hijo.claves.extend(derecho.claves)
            hijo.siguiente = derecho.siguiente
            hijos.pop(i+1)
            claves.pop(i)

    def imprimir(self, nodo=None, nivel=0):
        if nodo is None:
            nodo = self.raiz
        if isinstance(nodo, Hoja):
            print("    " * nivel, "Hoja:", nodo.claves)
        else:
            print("    " * nivel, "Interno:", nodo["claves"])
            for h in nodo["hijos"]:
                self.imprimir(h, nivel+1)
