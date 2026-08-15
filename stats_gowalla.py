#!/usr/bin/env python3
import sys   # Para leer argumentos de la línea de comandos
import os    # Para comprobar si el fichero existe y manejar rutas


def main():
    # Comprobamos que se ha pasado exactamente 1 argumento (el fichero de datos)
    if len(sys.argv) != 2:
        print("Uso: python stats_gowalla.py <fichero>")
        sys.exit(1)

    path = sys.argv[1]  # Ruta al fichero que nos pasan por línea de comandos

    # Comprobamos que el fichero existe
    if not os.path.isfile(path):
        print("Error: el fichero '{}' no existe".format(path))
        sys.exit(1)

    # Estructuras para acumular estadísticas
    usuarios = set()   # usuarios distintos (columna 1)
    lugares = set()    # lugares distintos (columna 5)
    filas = set()      # filas completas distintas
    num_julio = 0      # nº interacciones en 2010-07
    num_agosto = 0     # nº interacciones en 2010-08

    # Formato esperado de cada línea:
    # 0: user_id
    # 1: timestamp (YYYY-MM-DD...)
    # 2: lat
    # 3: lon
    # 4: place_id
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")  # Quitamos el salto de línea final
            if not line:
                continue  # Saltamos líneas vacías

            partes = line.split("\t")  # Separamos por tabulador
            if len(partes) < 5:
                # Si la línea no tiene al menos 5 columnas, la ignoramos
                continue

            user_id = partes[0]
            timestamp = partes[1]
            place_id = partes[4]

            # Añadimos al conjunto correspondiente (set = sin duplicados)
            usuarios.add(user_id)
            lugares.add(place_id)
            filas.add(line)  # La línea entera para contar filas distintas

            # Contadores por mes
            if timestamp.startswith("2010-07"):
                num_julio += 1
            if timestamp.startswith("2010-08"):
                num_agosto += 1

    # Imprimimos las estadísticas con el mismo formato que en Bash
    print("Estadisticas para {}".format(os.path.basename(path)))
    print("Numero de usuarios distintos: {}".format(len(usuarios)))
    print("Numero de localizaciones distintas: {}".format(len(lugares)))
    print("Numero de filas completas: {}".format(len(filas)))
    print("Numero de check-ins en 2010-07: {}".format(num_julio))
    print("Numero de check-ins en 2010-08: {}".format(num_agosto))


if __name__ == "__main__":
    main()
