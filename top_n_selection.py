import argparse


def parse_args():
    parser = argparse.ArgumentParser(
        description="Selecciona el top N de usuarios con más visitas."
    )
    parser.add_argument(
        "--input_file",
        required=True,
        help="Fichero de entrada con las 13 columnas (usuarios y visitas)."
    )
    parser.add_argument(
        "--top",
        type=int,
        required=True,
        help="Número de usuarios a mostrar en el top."
    )
    parser.add_argument(
        "--output_file",
        required=True,
        help="Fichero de salida donde escribir el top N de usuarios."
    )
    return parser.parse_args()


def read_user_counts(input_path):
    """
    Lee el fichero de entrada y cuenta cuántas visitas tiene cada usuario.
    Asume que:
      - El fichero está separado por tabuladores '\t'
      - La primera columna (índice 0) es el id de usuario
    """
    counts = {}

    # Se asume: fichero separado por tabuladores y el usuario está en la primera columna
    with open(input_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            cols = line.split("\t")   # <-- si fuese CSV, cambia a .split(",")
            user_id = cols[0]
            if user_id not in counts.keys():
                counts[user_id] = 0
            counts[user_id] += 1
    return counts


def heapify(arr, n, i):
    """
    Función auxiliar para mantener la propiedad de max-heap.

    arr: lista de (user_id, count)
    n: tamaño efectivo del heap
    i: índice a heapificar
    """
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    # Comparamos por el segundo elemento de la tupla: count
    if left < n and arr[left][1] > arr[largest][1]:
        largest = left
    if right < n and arr[right][1] > arr[largest][1]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(arr):
    """
    Heap sort clásico (max-heap).
    Ordena arr IN-PLACE en orden ascendente por count.
    Luego ya lo invertiremos para tener descendente.
    """
    n = len(arr)

    # Construir max-heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Extraer elementos uno a uno
    for i in range(n - 1, 0, -1):
        # Mover la raíz (máximo) al final
        arr[i], arr[0] = arr[0], arr[i]
        # heapify el heap reducido
        heapify(arr, i, 0)




def write_top_users(user_counts, top_n, output_path):
    """
    user_counts: dict {user_id: count}
    top_n: número de usuarios a seleccionar
    output_path: ruta del fichero de salida

    Salida: una línea por usuario, formato:
        user_id \t count
    ordenado de mayor a menor número de visitas.
    """
    # Pasamos el diccionario a lista de tuplas (user_id, count)
    items = list(user_counts.items())

    if not items:
        print("Aviso: no se han encontrado usuarios en el fichero de entrada.")

    # Ordenamos con HEAP SORT (implementado arriba)
    heap_sort(items)        # ahora está ASCENDENTE por count
    items.reverse()         # lo invertimos -> DESCENDENTE por count

    # Nos quedamos solo con el top N
    top_n = max(0, min(top_n, len(items)))
    top_items = items[:top_n]

    with open(output_path, "w", encoding="utf-8") as f:
        for user_id, count in top_items:
            # user_id y count separados por TAB
            f.write(f"{user_id}\n")

def main():
    args = parse_args()

    user_counts = read_user_counts(args.input_file)
    write_top_users(user_counts, args.top, args.output_file)


if __name__ == "__main__":
    main()
