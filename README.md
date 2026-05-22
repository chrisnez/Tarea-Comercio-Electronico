# ChrisnezShop - Tienda Online de Alimentos y Bebidas

**Proyecto Final - Comercio Electrónico**

Tienda e-commerce construida con **Odoo 17** y un módulo personalizado Python con **6 modelos propios**.

---

## 📋 Índice

- [Requisitos](#requisitos)
- [Instalación en Linux](#instalaci%C3%B3n-en-linux)
- [Instalación en Windows](#instalaci%C3%B3n-en-windows)
- [Uso Diario](#uso-diario)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Los 6 Modelos](#los-6-modelos-del-m%C3%B3dulo-food_store)
- [Funcionalidades](#funcionalidades)
- [Tecnologías](#tecnolog%C3%ADas)
- [Solución de Problemas](#soluci%C3%B3n-de-problemas)
- [Capturas](#capturas)

---

## Requisitos

### Hardware
| Componente | Mínimo | Recomendado |
|------------|--------|-------------|
| RAM | 2 GB | 4 GB |
| Disco | 2 GB libres | 5 GB libres |
| Procesador | Dual-core | Quad-core |

### Software
- **Python:** 3.9, 3.10 o 3.11 (NO 3.12+ ni 3.14, Odoo 17 no es compatible)
- **Base de datos:** PostgreSQL 14, 15 o 16
- **Sistema operativo:** Linux (Ubuntu/Debian/Fedora) o Windows 10/11

---

## Instalación en Linux

### 1. Instalar PostgreSQL y dependencias

```bash
# Ubuntu / Debian
sudo apt update
sudo apt install -y postgresql postgresql-client libpq-dev \
    python3-dev python3-pip build-essential libssl-dev \
    libffi-dev libxml2-dev libxslt1-dev libjpeg-dev \
    libtiff-dev liblcms2-dev libwebp-dev libopenjp2-7-dev \
    wget git xz-utils

# Fedora
sudo dnf install -y postgresql postgresql-server postgresql-devel \
    python3-devel python3-pip gcc gcc-c++ make openssl-devel \
    libffi-devel libxml2-devel libxslt-devel libjpeg-turbo-devel \
    libtiff-devel lcms2-devel libwebp-devel wget git
```

### 2. Configurar PostgreSQL

```bash
# Iniciar PostgreSQL (si no está corriendo)
sudo systemctl start postgresql
sudo systemctl enable postgresql  # Para que arranque solo al prender la PC

# Crear usuario y base de datos para Odoo
sudo -u postgres createuser --createdb --superuser odoo17
sudo -u postgres createdb food_store_db
sudo -u postgres psql -c "ALTER USER odoo17 WITH PASSWORD 'odoo17';"

# Verificar que funciona
psql -U odoo17 -d food_store_db -h localhost -c "SELECT 1;"  # Pide contraseña: odoo17
```

### 3. Descargar Odoo 17

```bash
# Ir al directorio del proyecto
cd /ruta/a/ChrisnezShop

# Opción A: Desde tarball (~175MB)
wget https://github.com/odoo/odoo/archive/refs/tags/17.0.tar.gz -O odoo.tar.gz
mkdir -p odoo
tar -xzf odoo.tar.gz -C odoo --strip-components=1

# Opción B: Desde Git (si tenés buena conexión)
git clone --depth 1 --branch 17.0 https://github.com/odoo/odoo.git odoo
```

### 4. Crear entorno virtual e instalar dependencias

```bash
# Asegurate de tener Python 3.11 (ver con python3 --version)
# Si tenés Python 3.12+, instalá Python 3.11 aparte:
# sudo apt install python3.11 python3.11-venv

# Crear el entorno virtual
python3.11 -m venv odoo/venv

# Activar el entorno virtual
source odoo/venv/bin/activate

# Instalar dependencias
pip install --upgrade pip wheel setuptools
pip install -r odoo/requirements.txt
pip install psycopg2-binary pillow lxml

# Verificar que todo está bien
python -c "import odoo; print('Odoo listo')"
```

### 5. Iniciar la tienda

```bash
# Opción 1: Con scripts automáticos
./scripts/iniciar_background.sh

# Opción 2: Manualmente en primer plano
source odoo/venv/bin/activate
python odoo/odoo-bin \
    --addons-path="odoo/addons,custom_addons" \
    -d food_store_db \
    --db_host=localhost \
    --db_port=5432 \
    --db_user=odoo17 \
    --db_password=odoo17 \
    --http-port=8069
```

### 6. Abrir en el navegador

```
http://localhost:8069
```

**Usuario:** admin
**Contraseña:** admin123

---

## Instalación en Windows

### 1. Instalar PostgreSQL en Windows

1. Descargar PostgreSQL desde https://www.postgresql.org/download/windows/
2. Durante la instalación, **anotá la contraseña** que ponés para el usuario `postgres`
3. Recordá el puerto (por defecto 5432)
4. Abrí **SQL Shell (psql)** y ejecutá:

```sql
CREATE USER odoo17 WITH PASSWORD 'odoo17' CREATEDB SUPERUSER;
CREATE DATABASE food_store_db OWNER odoo17;
```

### 2. Instalar Python 3.11

1. Descargar Python 3.11 desde https://www.python.org/downloads/release/python-3119/
2. **IMPORTANTE:** Marcar "Add Python to PATH" durante la instalación
3. Verificar en cmd: `python --version` → debe decir `3.11.x`

### 3. Descargar e instalar Odoo

```cmd
:: En el directorio del proyecto
cd C:\ruta\a\ChrisnezShop

:: Descargar Odoo (o copiarlo desde otro dispositivo)
:: Extraerlo en la carpeta odoo\

:: Crear entorno virtual
python -m venv odoo\venv

:: Activar entorno virtual
odoo\venv\Scripts\activate

:: Instalar dependencias
pip install --upgrade pip wheel setuptools
pip install -r odoo\requirements.txt
pip install psycopg2-binary pillow lxml
```

### 4. Iniciar en Windows

```cmd
:: Activar entorno virtual (cada vez que abras la terminal)
odoo\venv\Scripts\activate

:: Iniciar Odoo
python odoo\odoo-bin --addons-path="odoo\addons,custom_addons" -d food_store_db --db_host=localhost --db_port=5432 --db_user=odoo17 --db_password=odoo17 --http-port=8069
```

### 5. Abrir navegador

```
http://localhost:8069
```

---

## Uso Diario

### Iniciar la tienda

**Linux:**
```bash
./scripts/iniciar_background.sh
```

**Windows:** (no hay scripts .bat aún)
```cmd
odoo\venv\Scripts\activate
python odoo\odoo-bin --addons-path="odoo\addons,custom_addons" -d food_store_db --db_host=localhost --db_port=5432 --db_user=odoo17 --db_password=odoo17 --http-port=8069
```

### Detener la tienda

```bash
./scripts/detener.sh       # Linux
pkill -f odoo-bin          # Linux (alternativo)
# Windows: Ctrl+C en la terminal donde está corriendo
```

### Actualizar el módulo (tras hacer cambios en el código)

```bash
python odoo/odoo-bin --addons-path="odoo/addons,custom_addons" \
    -d food_store_db --db_host=localhost --db_port=5432 \
    --db_user=odoo17 --db_password=odoo17 --http-port=8069 \
    -u food_store
```

O desde la interfaz web: **Ajustes → Activar modo desarrollador → Apps → Actualizar Módulo "Food Store"**.

### Acceder a la base de datos (pgAdmin o psql)

```bash
psql -U odoo17 -d food_store_db -h localhost
# Contraseña: odoo17README.md lg.jpg
```

---

## Estructura del Proyecto

```
ChrisnezShop/
│
├── odoo/                          # ★ Motor Odoo 17 (no modificado)
│   ├── odoo-bin                   #   Ejecutable principal
│   ├── addons/                    #   Módulos nativos de Odoo
│   └── venv/                      #   Entorno virtual Python
│
├── custom_addons/                 # ★ Módulos personalizados
│   └── food_store/                #   ★★ NUESTRO MÓDULO ★★
│       ├── __manifest__.py         #   Declaración del módulo
│       ├── __init__.py
│       ├── models/                 #   6 modelos Python
│       │   ├── food_category.py    #     Categorías de alimentos
│       │   ├── food_supplier.py    #     Proveedores
│       │   ├── food_product.py     #     Extensión de producto.template
│       │   ├── food_order.py       #     Pedidos
│       │   ├── food_order_line.py  #     Líneas de pedido
│       │   └── food_review.py      #     Reseñas
│       ├── views/                  #   Vistas (interfaces XML)
│       │   ├── food_category_views.xml
│       │   ├── food_supplier_views.xml
│       │   ├── food_product_views.xml
│       │   ├── food_order_views.xml
│       │   ├── food_review_views.xml
│       │   ├── shop_views.xml      #     Override de tienda (sidebar)
│       │   ├── homepage_views.xml  #     Template homepage
│       │   └── menu_views.xml      #     Menú de navegación
│       ├── controllers/            #   Rutas HTTP
│       │   ├── __init__.py
│       │   └── food_store_controllers.py
│       ├── security/               #   Permisos de acceso
│       │   └── ir.model.access.csv
│       └── data/                   #   Datos de demostración
│           └── demo_data.xml
│
├── scripts/                       # ★ Scripts de utilidad
│   ├── iniciar.sh                  #   Iniciar en primer plano (terminal visible)
│   ├── iniciar_background.sh       #   Iniciar en segundo plano + abrir navegador
│   └── detener.sh                  #   Detener el servidor
│
├── screenshots/                   # Capturas de pantalla
│   ├── homepage.png
│   ├── shop.png
│   └── producto.png
│
├── README.md                      # Esta guía
├── .gitignore                     # Archivos ignorados por Git
└── odoo.conf                      # Configuración de Odoo
```

---

## Los 6 Modelos del Módulo food_store

Cada modelo es una clase Python que hereda de `models.Model` de Odoo y define campos, relaciones y comportamientos.

### 1. `food.category` — Categorías de Alimentos
| Campo | Tipo | Descripción |
|-------|------|-------------|
| `name` | Char | Nombre de la categoría |
| `description` | Text | Descripción |
| `icon` | Binary | Ícono representativo |
| `parent_id` | Many2one | Categoría padre (jerarquía) |
| `child_ids` | One2many | Subcategorías |
| `product_count` | Integer | Cantidad de productos (cálculo) |

### 2. `food.supplier` — Proveedores
| Campo | Tipo | Descripción |
|-------|------|-------------|
| `name` | Char | Nombre del proveedor |
| `contact_person` | Char | Persona de contacto |
| `email` | Char | Correo electrónico |
| `phone` | Char | Teléfono |
| `address` | Text | Dirección |
| `certifications` | Text | Certificaciones (orgánico, libre de gluten, etc.) |
| `delivery_zones` | Text | Zonas de entrega |
| `active` | Boolean | Activo/inactivo |
| `rating` | Selection | Calificación (1-5) |

### 3. `product.template` (Extensión) — Productos Alimenticios
| Campo | Tipo | Descripción |
|-------|------|-------------|
| `food_category_id` | Many2one | Categoría alimenticia |
| `nutritional_info` | Text | Información nutricional |
| `ingredients` | Text | Lista de ingredientes |
| `allergens` | Text | Alérgenos |
| `storage_temp` | Char | Temperatura de almacenamiento |
| `is_perishable` | Boolean | ¿Es perecedero? |
| `expiration_days` | Integer | Días de vencimiento |
| `expiration_date` | Date | Fecha de vencimiento |
| `origin_country` | Char | País de origen |
| `certifications` | Text | Certificaciones |

### 4. `food.order` — Pedidos
| Campo | Tipo | Descripción |
|-------|------|-------------|
| `order_number` | Char | Número de pedido (auto-generado) |
| `customer_id` | Many2one | Cliente |
| `order_date` | Datetime | Fecha del pedido |
| `state` | Selection | Estado (cotización, confirmado, enviado, entregado, cancelado) |
| `total_amount` | Float | Monto total |
| `delivery_method` | Selection | Método de entrega (retiro, envío, delivery) |
| `notes` | Text | Notas adicionales |
| `order_line_ids` | One2many | Líneas del pedido |

### 5. `food.order.line` — Líneas de Pedido
| Campo | Tipo | Descripción |
|-------|------|-------------|
| `order_id` | Many2one | Pedido al que pertenece |
| `product_id` | Many2one | Producto |
| `quantity` | Float | Cantidad |
| `unit_price` | Float | Precio unitario |
| `subtotal` | Float | Subtotal (cálculo) |

### 6. `food.review` — Reseñas de Productos
| Campo | Tipo | Descripción |
|-------|------|-------------|
| `product_id` | Many2one | Producto reseñado |
| `customer_id` | Many2one | Cliente que escribe |
| `rating` | Selection | Puntuación (1-5) |
| `title` | Char | Título de la reseña |
| `comment` | Text | Comentario detallado |
| `would_recommend` | Boolean | ¿Recomendaría el producto? |
| `is_approved` | Boolean | ¿Aprobada por moderación? |
| `created_at` | Datetime | Fecha de creación |

---

## Funcionalidades

### 🌐 Homepage Personalizada
- Hero section con gradient verde y llamado a la acción
- Productos destacados con imágenes y precios
- Grid de categorías con íconos
- Reseñas de clientes
- Banner final con oferta

### 🛒 Tienda Online (`/shop`)
- 20 productos con imágenes reales (Unsplash)
- Filtro lateral de categorías (Bebidas, Lácteos, Carnes, Panadería, Snacks)
- Búsqueda de productos
- Vista grid y lista

### 📋 Sistema de Reseñas
- API JSON para envío desde la tienda
- Moderación (aprobación manual)
- Visualización en homepage y página de producto

### 🛍️ Checkout Completo
- Carrito de compras
- Dirección de envío
- Método de pago
- Confirmación de pedido

---

## Tecnologías

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| Python | 3.11 | Lenguaje de programación (backend) |
| Odoo | 17.0 | Framework ERP / E-commerce |
| PostgreSQL | 14+ | Base de datos relacional |
| QWeb | - | Sistema de templates XML |
| Bootstrap | 5 | Framework CSS (responsive) |
| jQuery | 3 | Interactividad frontend |
| Pillow | 10+ | Procesamiento de imágenes |
| psycopg2 | 2.9 | Conexión Python-PostgreSQL |
| lxml | 4+ | Procesamiento XML |

---

## Solución de Problemas

### Error: "Python 3.14 is not supported"
- Tenés Python muy nuevo. Odoo 17 funciona con Python 3.9, 3.10 o 3.11.
- Solución: Instalá Python 3.11 con `pyenv` o desde el sitio oficial.

### Error: "Database connection refused"
- PostgreSQL no está corriendo.
- Solución Linux: `sudo systemctl start postgresql`
- Solución Windows: Iniciar servicio desde "Servicios" (services.msc)

### Error: "Module food_store not found"
- El módulo no está en la ruta de addons.
- Solución: Verificá que `--addons-path` incluya `custom_addons`.

### Error: 500 Internal Server al cargar la página
- Solución 1: `pkill -f odoo-bin` y reiniciar el server
- Solución 2: `python odoo/odoo-bin -u food_store -d food_store_db ...` (actualizar módulo)

### Error: "YourLogo" en lugar del logo
- El navegador guardó en caché el logo viejo.
- Solución: Ctrl+F5 para recarga forzada, o abrí en ventana de incógnito.

### El servidor no arranca desde los scripts del escritorio
- Abrí una terminal y ejecutá manualmente:
  ```bash
  cd /ruta/a/ChrisnezShop && ./scripts/iniciar_background.sh
  ```

---

## Capturas

![Homepage](screenshots/homepage.png)
*Homepage personalizada con hero, productos destacados y categorías*

![Tienda](screenshots/shop.png)
*Tienda online con filtro lateral de categorías*

![Producto](screenshots/producto.png)
*Página de detalle de producto con información nutricional*

---

## Licencia

**Proyecto educativo** — Código bajo licencia LGPL-3.0.

---

*ChrisnezShop — Proyecto Final de Comercio Electrónico*
