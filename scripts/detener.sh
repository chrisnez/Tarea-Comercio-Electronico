#!/bin/bash
# ============================================================
# ChrisnezShop - Detener servidor Odoo
# ============================================================
# Uso: ./scripts/detener.sh
# ============================================================

pkill -f "odoo-bin.*food_store_db" 2>/dev/null

if [ $? -eq 0 ]; then
    echo "Servidor ChrisnezShop detenido."
else
    echo "El servidor no estaba corriendo."
fi
