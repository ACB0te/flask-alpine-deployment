#!/bin/bash

lista_paquetes="python3 python3-dev git nano sudo bash gcc g++ musl-dev linux-headers wget curl htop"

for paquete in $lista_paquetes; do
    if apk list --installed | grep -q "^${paquete}-"; then
        echo "El paquete $paquete ya está instalado"
    else
        echo "Instalando el paquete $paquete"
        apk add $paquete
    fi
done

echo "Instalando libc-dev"
apk add libc-dev
