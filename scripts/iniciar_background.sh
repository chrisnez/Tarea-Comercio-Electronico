#!/bin/bash
# ============================================================
# ChrisnezShop - Iniciar servidor Odoo (segundo plano)
# ============================================================
# Uso: ./scripts/iniciar_background.sh
# El servidor corre en segundo plano. Abre automaticamente
# el navegador en http://localhost:8069
# ============================================================

DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$DIR"

# Matar instancia previa si existe
pkill -f "odoo-bin.*food_store_db" 2>/dev/null

# Activar entorno virtual
source odoo/venv/bin/activate

# Iniciar Odoo en segundo plano
nohup python odoo/odoo-bin \
    --addons-path="odoo/addons,custom_addons" \
    -d food_store_db \
    --db_host=localhost \
    --db_port=5432 \
    --db_user=odoo17 \
    --db_password=odoo17 \
    --http-port=8069 \
    > /dev/null 2>&1 &

sleep 5
xdg-open "http://localhost:8069" 2>/dev/null

echo ""
echo "=================================="
echo "  ChrisnezShop iniciada!"
echo "  http://localhost:8069"
echo "=================================="
