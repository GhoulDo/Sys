#!/bin/bash
# Script de auto-inicio para HACKER OS
# Este script se ejecutará automáticamente al iniciar el sistema

# Cambiar al directorio del proyecto
cd /workspace

# Ejecutar HACKER OS
python3 hacker_os.py

# Si hay algún error, mostrar mensaje
if [ $? -ne 0 ]; then
    echo "Error al iniciar HACKER OS"
    read -p "Presiona Enter para continuar..."
fi