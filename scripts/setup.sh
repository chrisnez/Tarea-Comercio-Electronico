#!/bin/bash
# ============================================================
# ChrisnezShop - Script de instalacion
# ============================================================
# Uso: bash scripts/setup.sh
# Descarga Odoo 17, crea el entorno virtual, instala
# dependencias, y configura la base de datos.
# ============================================================

set -e

DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$DIR"

echo "=================================="
echo "  ChrisnezShop - Instalacion"
echo "=================================="

# --- 1. Verificar Python ---
PYTHON=""
for cmd in python3.11 python3.10 python3; do
    if command -v $cmd &> /dev/null; then
        VER=$($cmd --version 2>&1 | grep -oP '\d+\.\d+')
        MAJOR=$(echo $VER | cut -d. -f1)
        MINOR=$(echo $VER | cut -d. -f2)
        if [ "$MAJOR" = "3" ] && [ "$MINOR" -ge "9" ] && [ "$MINOR" -le "11" ]; then
            PYTHON=$cmd
            echo "[OK] Python $VER encontrado: $PYTHON"
            break
        fi
    fi
done

if [ -z "$PYTHON" ]; then
    echo "[ERROR] Se necesita Python 3.9, 3.10 o 3.11."
    echo "        Instalalo desde https://www.python.org/downloads/"
    exit 1
fi

# --- 2. Verificar PostgreSQL ---
if command -v psql &> /dev/null; then
    echo "[OK] PostgreSQL encontrado"
else
    echo "[ADVERTENCIA] PostgreSQL no encontrado."
    echo "  Linux: sudo apt install postgresql postgresql-client"
    echo "  Windows: https://www.postgresql.org/download/windows/"
    echo ""
    echo "  Despues de instalar, ejecuta:"
    echo "    sudo -u postgres createuser --createdb --superuser odoo17"
    echo "    sudo -u postgres createdb food_store_db"
    echo "    sudo -u postgres psql -c \"ALTER USER odoo17 WITH PASSWORD 'odoo17';\""
    echo ""
fi

# --- 3. Descargar Odoo 17 ---
if [ -f "odoo/odoo-bin" ]; then
    echo "[OK] Odoo ya descargado"
else
    echo "[...] Descargando Odoo 17 (~175MB)..."
    mkdir -p odoo
    if command -v wget &> /dev/null; then
        wget https://github.com/odoo/odoo/archive/refs/tags/17.0.tar.gz -O odoo.tar.gz
    elif command -v curl &> /dev/null; then
        curl -L -o odoo.tar.gz https://github.com/odoo/odoo/archive/refs/tags/17.0.tar.gz
    else
        echo "[ERROR] Necesitas wget o curl para descargar Odoo."
        exit 1
    fi
    tar -xzf odoo.tar.gz -C odoo --strip-components=1
    rm -f odoo.tar.gz
    echo "[OK] Odoo descargado y extraido"
fi

# --- 4. Crear entorno virtual ---
if [ -d "odoo/venv" ]; then
    echo "[OK] Entorno virtual ya existe"
else
    echo "[...] Creando entorno virtual..."
    $PYTHON -m venv odoo/venv
    echo "[OK] Entorno virtual creado"
fi

# --- 5. Instalar dependencias ---
echo "[...] Instalando dependencias (puede tardar)..."
source odoo/venv/bin/activate
pip install --upgrade pip wheel setuptools -q
pip install -r odoo/requirements.txt -q
pip install psycopg2-binary pillow lxml -q

echo "[OK] Dependencias instaladas"

# --- 6. Verificar ---
echo ""
echo "=================================="
echo "  Instalacion completada!"
echo "=================================="
echo ""
echo "Para iniciar la tienda:"
echo "  ./scripts/iniciar_background.sh"
echo ""
echo "O manualmente:"
echo "  source odoo/venv/bin/activate"
echo "  python odoo/odoo-bin --addons-path=\"odoo/addons,custom_addons\" \\"
echo "      -d food_store_db --db_host=localhost --db_port=5432 \\"
echo "      --db_user=odoo17 --db_password=odoo17 --http-port=8069"
echo ""
echo "Abrir: http://localhost:8069"
echo "Usuario: admin / Contrasena: admin123"
