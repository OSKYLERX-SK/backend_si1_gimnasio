# Guía de Pruebas API - CU13 Administrar Disciplina

## 🔐 Paso 1: Login como Instructor

### Petición:

```
POST http://localhost:8000/api/login/
Content-Type: application/json

{
  "username": "instructor1",
  "password": "instructor123"
}
```

### Respuesta esperada:

```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**⚠️ IMPORTANTE:** Copia el valor de `"access"` (el token JWT). Lo necesitarás para las siguientes peticiones.

---

## 📋 Paso 2: Ver Disciplinas del Instructor

### Petición:

```
GET http://localhost:8000/api/disciplinas/
Authorization: Bearer {TU_TOKEN_AQUI}
```

**Reemplaza `{TU_TOKEN_AQUI}` con el token que copiaste del login.**

### Respuesta esperada:

```json
[
  {
    "id": 1,
    "nombre": "CrossFit",
    "grupo": "Funcional",
    "descripcion": "Entrenamiento funcional de alta intensidad",
    "cupo": 25,
    "sala": 1,
    "sala_nombre": "Sala Principal",
    "instructor": 1,
    "instructor_nombre": "Carlos Pérez"
  },
  {
    "id": 2,
    "nombre": "Spinning",
    "grupo": "Cardio",
    "descripcion": "Ciclismo indoor con música motivadora",
    "cupo": 20,
    "sala": 2,
    "sala_nombre": "Sala de Spinning",
    "instructor": 1,
    "instructor_nombre": "Carlos Pérez"
  },
  ...
]
```

**Nota:** Solo verás las disciplinas asignadas a instructor1 (CrossFit, Spinning, Zumba, Boxeo)

---

## 🎯 Paso 3: Ver Mis Disciplinas (Endpoint Especial)

### Petición:

```
GET http://localhost:8000/api/disciplinas/mis-disciplinas/
Authorization: Bearer {TU_TOKEN_AQUI}
```

### Respuesta esperada:

```json
{
  "count": 4,
  "instructor": "Carlos Pérez",
  "disciplinas": [
    {
      "id": 1,
      "nombre": "CrossFit",
      "grupo": "Funcional",
      "descripcion": "Entrenamiento funcional de alta intensidad",
      "cupo": 25,
      "sala": 1,
      "sala_nombre": "Sala Principal",
      "instructor": 1,
      "instructor_nombre": "Carlos Pérez"
    },
    ...
  ]
}
```

---

## ❌ Paso 4: Intentar Crear Disciplina (Debe Fallar)

### Petición:

```
POST http://localhost:8000/api/disciplinas/
Authorization: Bearer {TU_TOKEN_AQUI}
Content-Type: application/json

{
  "nombre": "Aeróbicos",
  "grupo": "Cardio",
  "cupo": 30,
  "sala": 1,
  "instructor": 1
}
```

### Respuesta esperada:

```json
{
  "detail": "You do not have permission to perform this action."
}
```

**Status Code:** 403 Forbidden

**Esto es correcto:** Los instructores NO pueden crear disciplinas, solo los administradores.

---

## ✅ Paso 5: Login como Administrador

### Petición:

```
POST http://localhost:8000/api/login/
Content-Type: application/json

{
  "username": "admin",
  "password": "fail2025"
}
```

### Respuesta esperada:

```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Copia el nuevo token de admin.**

---

## ✅ Paso 6: Crear Disciplina como Admin

### Petición:

```
POST http://localhost:8000/api/disciplinas/
Authorization: Bearer {TOKEN_DE_ADMIN}
Content-Type: application/json

{
  "nombre": "Aeróbicos",
  "grupo": "Cardio",
  "descripcion": "Clase de aeróbicos con música",
  "cupo": 30,
  "sala": 1,
  "instructor": 1
}
```

### Respuesta esperada:

```json
{
  "id": 7,
  "nombre": "Aeróbicos",
  "grupo": "Cardio",
  "descripcion": "Clase de aeróbicos con música",
  "cupo": 30,
  "sala": 1,
  "sala_nombre": "Sala Principal",
  "instructor": 1,
  "instructor_nombre": "Carlos Pérez"
}
```

**Status Code:** 201 Created

---

## 📊 Resumen de Pruebas

| Acción              | Usuario     | Endpoint                              | Resultado Esperado        |
| ------------------- | ----------- | ------------------------------------- | ------------------------- |
| Login               | instructor1 | POST /api/login/                      | ✅ Token JWT              |
| Ver disciplinas     | instructor1 | GET /api/disciplinas/                 | ✅ Solo sus 4 disciplinas |
| Ver mis disciplinas | instructor1 | GET /api/disciplinas/mis-disciplinas/ | ✅ Info detallada         |
| Crear disciplina    | instructor1 | POST /api/disciplinas/                | ❌ 403 Forbidden          |
| Login               | admin       | POST /api/login/                      | ✅ Token JWT              |
| Crear disciplina    | admin       | POST /api/disciplinas/                | ✅ 201 Created            |

---

## 🛠️ Usando Thunder Client en VS Code

### Configuración:

1. Abre Thunder Client (icono de rayo en la barra lateral)
2. Click en "New Request"
3. Configura cada petición:

**Para Login:**

- Method: POST
- URL: `http://localhost:8000/api/login/`
- Body → JSON:
  ```json
  {
    "username": "instructor1",
    "password": "instructor123"
  }
  ```
- Click "Send"

**Para Ver Disciplinas:**

- Method: GET
- URL: `http://localhost:8000/api/disciplinas/`
- Headers → Add:
  - Key: `Authorization`
  - Value: `Bearer eyJ0eXAiOiJKV1Qi...` (tu token)
- Click "Send"

---

## 🔍 Verificación de Permisos

### ✅ Lo que DEBE funcionar:

- Instructor puede hacer login
- Instructor puede ver sus disciplinas
- Instructor puede ver detalle de sus disciplinas
- Admin puede crear/editar/eliminar disciplinas

### ❌ Lo que NO debe funcionar:

- Instructor NO puede crear disciplinas
- Instructor NO puede editar disciplinas
- Instructor NO puede eliminar disciplinas
- Instructor NO puede ver disciplinas de otros instructores

---

## 💡 Tips

1. **Guarda el token:** Copia el token después del login y úsalo en todas las peticiones
2. **Token expira:** Si recibes error 401, haz login nuevamente
3. **Usa Collections:** En Thunder Client puedes guardar las peticiones en una colección para reutilizarlas
4. **Variables de entorno:** Puedes crear una variable `{{token}}` en Thunder Client para no copiar/pegar el token cada vez
