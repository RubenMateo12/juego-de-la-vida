class Array2D:
    """ADT Array2D: una matriz 2D simple para manejar el juego de la vida."""
    def __init__(self, filas, columnas, valor_inicial=0):
        self.filas = filas
        self.columnas = columnas
        self.data = [[valor_inicial for _ in range(columnas)] for _ in range(filas)]

    def get(self, fila, columna):
        return self.data[fila][columna]

    def set(self, fila, columna, valor):
        self.data[fila][columna] = valor

    def __str__(self):
        # Representa la matriz en consola, con O = viva, . = muerta
        resultado = ""
        for fila in self.data:
            for celula in fila:
                resultado += "O" if celula else "."
            resultado += "\n"
        return resultado

    def copiar(self):
        copia = Array2D(self.filas, self.columnas)
        for i in range(self.filas):
            for j in range(self.columnas):
                copia.set(i, j, self.get(i, j))
        return copia


def contar_vecinos_vivos(tablero, fila, columna):
    """Cuenta el número de vecinos vivos alrededor de una célula."""
    vecinos = [(-1, -1), (-1, 0), (-1, 1),
               (0, -1),           (0, 1),
               (1, -1),  (1, 0),  (1, 1)]
    
    cuenta = 0
    for dr, dc in vecinos:
        r, c = fila + dr, columna + dc
        if 0 <= r < tablero.filas and 0 <= c < tablero.columnas:
            cuenta += tablero.get(r, c)
    return cuenta


def siguiente_generacion(tablero):
    """Calcula la siguiente generación del juego de la vida."""
    nueva_gen = tablero.copiar()
    for i in range(tablero.filas):
        for j in range(tablero.columnas):
            vecinos = contar_vecinos_vivos(tablero, i, j)
            if tablero.get(i, j) == 1:  # Célula viva
                if vecinos < 2 or vecinos > 3:
                    nueva_gen.set(i, j, 0)  # Muere
            else:  # Célula muerta
                if vecinos == 3:
                    nueva_gen.set(i, j, 1)  # Nace
    return nueva_gen


# ----------------- MAIN -----------------
def main():
    filas, columnas = 6, 6  # Tamaño del tablero
    tablero = Array2D(filas, columnas)
    
    # Configuración inicial (patrón "glider")
    tablero.set(1, 2, 1)
    tablero.set(2, 3, 1)
    tablero.set(3, 1, 1)
    tablero.set(3, 2, 1)
    tablero.set(3, 3, 1)

    print("Generación 0:")
    print(tablero)

    generaciones = 10
    for gen in range(1, generaciones + 1):
        tablero = siguiente_generacion(tablero)
        print(f"Generación {gen}:")
        print(tablero)


if __name__ == "__main__":
    main()
