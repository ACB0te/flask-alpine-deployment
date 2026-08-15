#!/usr/bin/env bash

URL="https://drive.google.com/uc?export=download&id=1PHWBGuwDHw4ZEIlCbgMTiEUrG8FmlJK2"
PATH_MAIN_PYTHON="ProyectoFUSO/generate_maps.py"
PATH_GOWALLA_FILES="DatasetsGowalla/"
PATH_OUTPUT_GOWALLA_FILES="ProyectoFUSO/templates/html_files/"
ARCHIVO_ZIP="DatasetsGowalla.zip"

# Descargar y descomprimir
wget --no-check-certificate -q --output-document "$ARCHIVO_ZIP" "$URL"
unzip -o "$ARCHIVO_ZIP"

# Crear directorios
mkdir -p "archivos_filtrados"
mkdir -p "localizaciones"

# Inicializar el fichero de localizaciones (vaciar si ya existía)
: > "localizaciones/ALL_LOCATIONS.txt"

# Activar entorno virtual (ajusta la ruta si hace falta)
source venv_flask/bin/activate

for fichero in "${PATH_GOWALLA_FILES}"*
do
    base=$(basename "$fichero")          # Ej: ElPasoGowalla.txt
    ciudad=${base%Gowalla.txt}           # Ej: ElPaso

    # Generar ficheros filtrados
    cut -d$'\t' -f1,2,5 "$fichero" > "archivos_filtrados/${ciudad}filtered.txt"
    cut -d$'\t' -f3,4,5 "$fichero" >> "localizaciones/ALL_LOCATIONS.txt"

    # Estadísticas en Bash
    numero_usuarios=$(cut -d$'\t' -f1 "$fichero" | sort -u | wc -l)
    numero_lugares=$(cut -d$'\t' -f5 "$fichero" | sort -u | wc -l)
    numero_filas_distintas=$(sort "$fichero" | uniq | wc -l)
    numero_filas_julio=$(grep "2010-07" "$fichero" | wc -l)
    numero_filas_agosto=$(grep "2010-08" "$fichero" | wc -l)

    echo "Estadisticas para ${base}"
    echo "Numero de usuarios distintos: $numero_usuarios"
    echo "Numero de localizaciones distintas: $numero_lugares"
    echo "Numero de filas completas: $numero_filas_distintas"
    echo "Numero de check-ins en 2010-07: $numero_filas_julio"
    echo "Numero de check-ins en 2010-08: $numero_filas_agosto"
    echo

    # Estadísticas en Python para comparar
    python3 stats_gowalla.py "$fichero"

    # Mapas globales por ciudad
    python3 "$PATH_MAIN_PYTHON" \
        --input_file "$fichero" \
        --city_name "$ciudad" \
        --output_html "${PATH_OUTPUT_GOWALLA_FILES}${ciudad}GowallaMap.html"

    # Top 5 usuarios con más visitas (sobre el fichero filtrado)
    python3 "top_n_selection.py" \
        --input_file "archivos_filtrados/${ciudad}filtered.txt" \
        --top 5 \
        --output_file "${ciudad}_top5.txt"

    # Mapas individuales para esos usuarios
    while read -r linea
    do
        echo "Generando mapa individual para ciudad ${ciudad}, usuario ${linea}"
        python3 "generate_individual_maps.py" \
            --user_id "$linea" \
            --city_name "$ciudad" \
            --input_file "$fichero" \
            --output_html "${PATH_OUTPUT_GOWALLA_FILES}${ciudad}_${linea}_top5.html"
            # Si generate_individual_maps.py usa --output_file en lugar de --output_html,
            # cámbialo aquí.
    done < "${ciudad}_top5.txt"

done
