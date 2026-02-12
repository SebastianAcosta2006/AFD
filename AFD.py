import sys

# Definicion del afd
transiciones = {
    ('q1', '0'): 'q1',
    ('q1', '1'): 'q2',
    ('q2', '0'): 'q3',
    ('q2', '1'): 'q1',
    ('q3', '0'): 'q2',
    ('q3', '1'): 'q3'
}

estado_inicial = 'q1'
estados_aceptacion = {'q3'}

def procesar_cadena(cadena):
    estado_actual = estado_inicial

    for simbolo in cadena:
        if (estado_actual, simbolo) in transiciones:
            estado_actual = transiciones[(estado_actual, simbolo)]
        else:
            return False

    return estado_actual in estados_aceptacion
def main():
    if len(sys.argv) != 2:
        return

    archivo = sys.argv[1]

    try:
        with open(archivo, 'r') as f:
            lineas = f.readlines()

        for linea in lineas:
            cadena = linea.strip()
            if procesar_cadena(cadena):
                print("ACEPTA")
            else:
                print("NOACEPTA")

    except FileNotFoundError:
        pass


if __name__ == "__main__":
    main()
