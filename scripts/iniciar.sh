#!/bin/bash
# ============================================================
# ChrisnezShop - Iniciar servidor Odoo (primer plano)
# ============================================================
# Uso: ./scripts/iniciar.sh
# El servidor se ejecuta en esta terminal. Cerrala para apagar.
# ============================================================

DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$DIR"

# Activar entorno virtual
source odoo/venv/bin/activate

# Iniciar Odoo
echo "=================================="
echo "  ChrisnezShop - Iniciando..."
echo "=================================="
python odoo/odoo-bin \
    --addons-path="odoo/addons,custom_addons" \
    -d food_store_db \
    --db_host=localhost \
    --db_port=5432 \
    --db_user=odoo17 \
    --db_password=odoo17 \
    --http-port=8069

echo ""
echo "Servidor detenido."
