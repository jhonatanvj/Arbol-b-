class Hoja:
    def __init__(self, orden):
        self.orden = orden
        self.claves = []
        self.valores = []
        self.siguiente = None 

    def insertar(self, clave, valor):
        """Inserta en orden"""
        i = 0
        while i < len(self.claves) and self.claves[i] < clave:
            i += 1
        self.claves.insert(i, clave)
        self.valores.insert(i, valor)

    def esta_llena(self):
        return len(self.claves) >= self.orden

    def dividir(self):
        """Divide la hoja en dos mitades"""
        n = len(self.claves)
        mitad = n // 2
        if n % 2 == 0: 
            mitad -= 1

        derecha = Hoja(self.orden)
        derecha.claves = self.claves[mitad+1:]
        derecha.valores = self.valores[mitad+1:]

        self.claves = self.claves[:mitad+1]
        self.valores = self.valores[:mitad+1]

        derecha.siguiente = self.siguiente
        self.siguiente = derecha

        return derecha, derecha.claves[0]

    def eliminar(self, clave):
        """Elimina clave si existe"""
        if clave in self.claves:
            i = self.claves.index(clave)
            self.claves.pop(i)
            self.valores.pop(i)
            return True
        return False
