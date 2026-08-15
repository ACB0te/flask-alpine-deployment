import os
import requests

BASE_URL = "http://127.0.0.1:5000"   # <-- CAMBIA ESTO A TU IP:PUERTO
TRAIN_ENDPOINT = "/train"
DATASET = "iris"
MODEL = "RandomForest"
OUTPUT_DIR = "figures"               # carpeta donde guardar las imágenes

# Crear carpeta de salida si no existe
os.makedirs(OUTPUT_DIR, exist_ok=True)

def main():
    for i in range(1, 10):  # 0.1, 0.2, ..., 0.9
        train_size_str = f"{i/10}"
        test_size_str = f"{1 - i/10}"

        data = {
            "dataset": DATASET,
            "model": MODEL,
            "train_size": train_size_str,
            "test_size": test_size_str,
        }

        url_train = BASE_URL + TRAIN_ENDPOINT

        # Petición POST para entrenar y generar la figura
        response = requests.post(url_train, data=data)

        if response.status_code != 200:
            print(f"  [ERROR] status_code={response.status_code}, se salta esta combinación.")
            continue

        # El nombre del fichero de la figura según la función train():
        # result_name = dataset_name + "Tr" + tr_size + "Tst" + ts_size + ".png"
        result_name = f"{DATASET}Tr{train_size_str}Tst{test_size_str}.png"

        # Las figuras están en /static/<result_name> después de la IP y el puerto
        img_url = f"{BASE_URL}/static/{result_name}"
        print(f"  Descargando imagen desde {img_url}")

        img_response = requests.get(img_url)

        if img_response.status_code == 200:
            output_path = os.path.join(OUTPUT_DIR, result_name)
            with open(output_path, "wb") as f:
                f.write(img_response.content)
            print(f"  [OK] Guardada en {output_path}")
        else:
            print(f"  [ERROR] al descargar la imagen (status_code={img_response.status_code})")

if __name__ == "__main__":
    main()
