# 🚀 Guía para Levantar el Proyecto

Esta guía te ayudará a levantar el proyecto completo (Backend + Frontend) en tu entorno local.

---

## 📋 Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

- ✅ **Python 3.x** (para el backend Django)
- ✅ **Node.js y npm** (para el frontend React)
- ✅ **PostgreSQL** (base de datos)
- ✅ **Git** (opcional, para control de versiones)

---

## 🗂️ Estructura del Proyecto

```
proyecto (oficial)/
├── Srprint2_drf-si1/          # Backend (Django REST Framework)
└── Sprint2-React-Si1/         # Frontend (React + Vite)
```

---

## ⚙️ Configuración Inicial (Solo la primera vez)

### 1️⃣ Configurar el Backend

#### **Paso 1: Navegar a la carpeta del backend**

```powershell
cd "d:\proyectos_de_informatica\SI1 2-2025\proyecto (oficial)\Srprint2_drf-si1"
```

#### **Paso 2: Crear y activar el entorno virtual**

```powershell
# Crear el entorno virtual (solo la primera vez)
python -m venv venv

# Activar el entorno virtual
.\venv\Scripts\Activate
```

> **Nota:** Cuando el entorno virtual esté activado, verás `(venv)` al inicio de tu línea de comandos.

#### **Paso 3: Instalar dependencias**

```powershell
pip install -r requirements.txt
```

#### **Paso 4: Configurar el archivo `.env`**

Crea o edita el archivo `.env` en la raíz del backend con las siguientes variables:

```env
# --- STRIPE CONFIGURATION ---
STRIPE_PUBLISHABLE_KEY=pk_test_tu_clave_publica_aqui
STRIPE_SECRET_KEY=sk_test_tu_clave_secreta_aqui
STRIPE_WEBHOOK_SECRET=whsec_tu_webhook_secret_aqui

# --- FRONTEND URL ---
FRONTEND_URL=http://localhost:5173

# --- DATABASE CONFIGURATION (PostgreSQL) ---
DB_NAME=si1_db
DB_USER=postgres
DB_PASSWORD=tu_password_aqui
DB_HOST=localhost
DB_PORT=5432
```

> **Importante:** Reemplaza los valores de ejemplo con tus credenciales reales.

#### **Paso 5: Crear la base de datos en PostgreSQL**

Abre **pgAdmin** o **SQL Shell (psql)** y ejecuta:

```sql
CREATE DATABASE si1_db;
```

#### **Paso 6: Ejecutar migraciones**

```powershell
python manage.py migrate
```

#### **Paso 7: Crear roles y usuario administrador**

```powershell
# Crear los roles del sistema
python manage.py populate_roles

# Crear el usuario administrador
python manage.py create_default_superuser
```

**Credenciales del administrador creado:**

- **Usuario:** `admin`
- **Contraseña:** `fail2025`
- **Rol:** Administrador (permisos completos)

---

### 2️⃣ Configurar el Frontend

#### **Paso 1: Navegar a la carpeta del frontend**

```powershell
cd "d:\proyectos_de_informatica\SI1 2-2025\proyecto (oficial)\Sprint2-React-Si1"
```

#### **Paso 2: Instalar dependencias**

```powershell
npm install
```

#### **Paso 3: Configurar el archivo `.env`**

Verifica que el archivo `.env` en la raíz del frontend tenga:

```env
VITE_API_URL=http://localhost:8000/api/
```

---

## 🚀 Levantar el Proyecto (Uso diario)

### **Orden recomendado: Backend primero, luego Frontend**

### 1️⃣ Levantar el Backend

**Terminal 1 - Backend:**

```powershell
# Navegar a la carpeta del backend
cd "d:\proyectos_de_informatica\SI1 2-2025\proyecto (oficial)\Srprint2_drf-si1"

# Activar el entorno virtual
.\venv\Scripts\Activate

# Levantar el servidor Django
python manage.py runserver
```

✅ **El backend estará corriendo en:** http://localhost:8000

> **Nota:** Verás un mensaje de advertencia sobre "development server". Esto es normal y esperado.

---

### 2️⃣ Levantar el Frontend

**Terminal 2 - Frontend (nueva terminal):**

```powershell
# Navegar a la carpeta del frontend
cd "d:\proyectos_de_informatica\SI1 2-2025\proyecto (oficial)\Sprint2-React-Si1"

# Levantar el servidor de desarrollo
npm run dev
```

✅ **El frontend estará corriendo en:** http://localhost:5173

---

## 🌐 Acceder a la Aplicación

1. Abre tu navegador en: **http://localhost:5173**
2. Inicia sesión con las credenciales del administrador:
   - **Usuario:** `admin`
   - **Contraseña:** `fail2025`

---

## 🛑 Detener los Servidores

Para detener cualquiera de los servidores:

1. Ve a la terminal donde está corriendo
2. Presiona **Ctrl + C**

---

## 🔧 Comandos Útiles

### Backend (Django)

```powershell
# Crear un nuevo superusuario manualmente
python manage.py createsuperuser

# Acceder al shell de Django
python manage.py shell

# Crear nuevas migraciones después de cambios en modelos
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate

# Acceder al panel de administración de Django
# http://localhost:8000/admin
```

### Frontend (React)

```powershell
# Instalar una nueva dependencia
npm install nombre-del-paquete

# Construir para producción
npm run build

# Previsualizar el build de producción
npm run preview
```

---

## ⚠️ Solución de Problemas Comunes

### **Error: "No module named 'django'"**

**Solución:** Asegúrate de haber activado el entorno virtual con `.\venv\Scripts\Activate`

### **Error: "Connection refused" en el frontend**

**Solución:** Verifica que el backend esté corriendo en http://localhost:8000

### **Error de base de datos**

**Solución:**

1. Verifica que PostgreSQL esté corriendo
2. Confirma que las credenciales en `.env` sean correctas
3. Asegúrate de que la base de datos `si1_db` exista

### **Error: "STRIPE_SECRET_KEY not found"**

**Solución:** Configura las claves de Stripe en el archivo `.env` del backend

---

## 📚 Recursos Adicionales

- **Django Documentation:** https://docs.djangoproject.com/
- **React Documentation:** https://react.dev/
- **Vite Documentation:** https://vitejs.dev/
- **Stripe Documentation:** https://stripe.com/docs

---

## 📝 Notas Importantes

1. **Siempre levanta el backend antes que el frontend** para evitar errores de conexión
2. **Mantén ambas terminales abiertas** mientras trabajas en el proyecto
3. **El entorno virtual debe estar activado** cada vez que trabajes con el backend
4. **Los archivos `.env` NO deben subirse a Git** (ya están en `.gitignore`)
5. **Usa las claves de prueba de Stripe** para desarrollo (empiezan con `pk_test_` y `sk_test_`)

---

## ✅ Checklist Rápido

Antes de empezar a trabajar, verifica:

- [ ] PostgreSQL está corriendo
- [ ] Entorno virtual activado (ves `(venv)` en la terminal)
- [ ] Archivo `.env` configurado en el backend
- [ ] Archivo `.env` configurado en el frontend
- [ ] Backend corriendo en http://localhost:8000
- [ ] Frontend corriendo en http://localhost:5173

---

**¡Listo! Tu proyecto debería estar funcionando correctamente.** 🎉
