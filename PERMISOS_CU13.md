# Sistema de Permisos por Rol - CU13 Administrar Disciplina

## 🔐 Permisos Implementados

### 👨‍💼 **Administrador**

**Permisos:** CRUD Completo (Crear, Leer, Actualizar, Eliminar)

| Acción                    | Endpoint                           | Permitido |
| ------------------------- | ---------------------------------- | --------- |
| Ver todas las disciplinas | `GET /api/disciplinas/`            | ✅ Sí     |
| Ver detalle               | `GET /api/disciplinas/{id}/`       | ✅ Sí     |
| Crear disciplina          | `POST /api/disciplinas/`           | ✅ Sí     |
| Actualizar disciplina     | `PUT/PATCH /api/disciplinas/{id}/` | ✅ Sí     |
| Eliminar disciplina       | `DELETE /api/disciplinas/{id}/`    | ✅ Sí     |

**Ejemplo de uso:**

```bash
# Login como admin
POST /api/login/
{
  "username": "admin",
  "password": "fail2025"
}

# Ver todas las disciplinas
GET /api/disciplinas/
Authorization: Bearer {token}

# Crear nueva disciplina
POST /api/disciplinas/
Authorization: Bearer {token}
{
  "nombre": "Aeróbicos",
  "grupo": "Cardio",
  "cupo": 30,
  "sala": 1,
  "instructor": 1
}
```

---

### 👨‍🏫 **Instructor**

**Permisos:** Solo lectura de SUS disciplinas asignadas

| Acción                | Endpoint                                | Permitido | Nota                       |
| --------------------- | --------------------------------------- | --------- | -------------------------- |
| Ver sus disciplinas   | `GET /api/disciplinas/`                 | ✅ Sí     | Solo ve las asignadas a él |
| Ver detalle           | `GET /api/disciplinas/{id}/`            | ✅ Sí     | Solo si está asignado      |
| Ver mis disciplinas   | `GET /api/disciplinas/mis-disciplinas/` | ✅ Sí     | Endpoint especial          |
| Crear disciplina      | `POST /api/disciplinas/`                | ❌ No     | Solo admin                 |
| Actualizar disciplina | `PUT/PATCH /api/disciplinas/{id}/`      | ❌ No     | Solo admin                 |
| Eliminar disciplina   | `DELETE /api/disciplinas/{id}/`         | ❌ No     | Solo admin                 |

**Ejemplo de uso:**

```bash
# Login como instructor1
POST /api/login/
{
  "username": "instructor1",
  "password": "instructor123"
}

# Ver SOLO mis disciplinas asignadas
GET /api/disciplinas/
Authorization: Bearer {token}

# Respuesta: Solo verá CrossFit, Spinning, Zumba, Boxeo (las que tiene asignadas)

# Endpoint especial para instructores
GET /api/disciplinas/mis-disciplinas/
Authorization: Bearer {token}

# Respuesta:
{
  "count": 4,
  "instructor": "Carlos Pérez",
  "disciplinas": [
    {
      "id": 1,
      "nombre": "CrossFit",
      "grupo": "Funcional",
      "cupo": 25,
      "sala": 1,
      "sala_nombre": "Sala Principal",
      "instructor": 1,
      "instructor_nombre": "Carlos Pérez"
    },
    ...
  ]
}

# Intentar crear (dará error 403 Forbidden)
POST /api/disciplinas/
Authorization: Bearer {token}
{...}
# Error: No tiene permisos de administrador
```

---

### 👤 **Cliente / Nutricionista**

**Permisos:** Solo lectura de TODAS las disciplinas

| Acción                    | Endpoint                           | Permitido | Nota                 |
| ------------------------- | ---------------------------------- | --------- | -------------------- |
| Ver todas las disciplinas | `GET /api/disciplinas/`            | ✅ Sí     | Ven todas            |
| Ver detalle               | `GET /api/disciplinas/{id}/`       | ✅ Sí     | Cualquier disciplina |
| Crear disciplina          | `POST /api/disciplinas/`           | ❌ No     | Solo admin           |
| Actualizar disciplina     | `PUT/PATCH /api/disciplinas/{id}/` | ❌ No     | Solo admin           |
| Eliminar disciplina       | `DELETE /api/disciplinas/{id}/`    | ❌ No     | Solo admin           |

**Ejemplo de uso:**

```bash
# Login como cliente
POST /api/login/
{
  "username": "cliente1",
  "password": "cliente123"
}

# Ver todas las disciplinas disponibles
GET /api/disciplinas/
Authorization: Bearer {token}

# Respuesta: Verá TODAS las disciplinas (CrossFit, Spinning, Yoga, etc.)

# Intentar crear (dará error 403 Forbidden)
POST /api/disciplinas/
Authorization: Bearer {token}
{...}
# Error: No tiene permisos de administrador
```

---

## 🔍 Cómo Funciona Internamente

### 1. **Filtrado de Queryset (`get_queryset`)**

El método `get_queryset()` filtra automáticamente las disciplinas según el rol:

```python
def get_queryset(self):
    user = self.request.user

    # Administrador: ve todas
    if user.is_superuser or user.rol.nombre == 'Administrador':
        return Disciplina.objects.all()

    # Instructor: ve solo las suyas
    try:
        instructor = Instructor.objects.get(usuario=user)
        return Disciplina.objects.filter(instructor=instructor)
    except Instructor.DoesNotExist:
        pass

    # Otros: ven todas (solo lectura)
    return Disciplina.objects.all()
```

### 2. **Permisos por Acción (`get_permissions`)**

El método `get_permissions()` controla qué acciones puede realizar cada rol:

```python
def get_permissions(self):
    # Acciones de escritura: solo admin
    if self.action in ['create', 'update', 'partial_update', 'destroy']:
        return [IsAuthenticated(), IsAdministrador()]

    # Acciones de lectura: cualquier autenticado
    return [IsAuthenticated()]
```

---

## 📊 Tabla Resumen de Permisos

| Rol               | Ver Todas | Ver Propias | Crear | Editar | Eliminar |
| ----------------- | --------- | ----------- | ----- | ------ | -------- |
| **Administrador** | ✅        | ✅          | ✅    | ✅     | ✅       |
| **Instructor**    | ❌        | ✅          | ❌    | ❌     | ❌       |
| **Cliente**       | ✅        | N/A         | ❌    | ❌     | ❌       |
| **Nutricionista** | ✅        | N/A         | ❌    | ❌     | ❌       |

---

## 🧪 Casos de Prueba

### Caso 1: Administrador crea disciplina

```bash
POST /api/disciplinas/
Authorization: Bearer {admin_token}
{
  "nombre": "Pilates Avanzado",
  "grupo": "Mente-Cuerpo",
  "cupo": 10,
  "sala": 3,
  "instructor": 2
}

# Resultado: ✅ 201 Created
```

### Caso 2: Instructor intenta crear disciplina

```bash
POST /api/disciplinas/
Authorization: Bearer {instructor_token}
{...}

# Resultado: ❌ 403 Forbidden
# Error: "No tiene permisos de administrador"
```

### Caso 3: Instructor ve sus disciplinas

```bash
GET /api/disciplinas/
Authorization: Bearer {instructor1_token}

# Resultado: ✅ 200 OK
# Respuesta: Solo disciplinas con instructor_id=1
```

### Caso 4: Cliente ve todas las disciplinas

```bash
GET /api/disciplinas/
Authorization: Bearer {cliente_token}

# Resultado: ✅ 200 OK
# Respuesta: Todas las disciplinas (6 en total)
```

### Caso 5: Instructor usa endpoint especial

```bash
GET /api/disciplinas/mis-disciplinas/
Authorization: Bearer {instructor1_token}

# Resultado: ✅ 200 OK
# Respuesta:
{
  "count": 4,
  "instructor": "Carlos Pérez",
  "disciplinas": [...]
}
```

---

## 🎯 Cumplimiento del CU13

✅ **Solo el Administrador administra disciplinas** - Implementado
✅ **Instructores no pueden modificar** - Implementado
✅ **Cada rol ve lo que le corresponde** - Implementado
✅ **Validaciones de permisos** - Implementado

---

## 📝 Notas Importantes

1. **Seguridad:** Los permisos se validan en el backend, no se puede saltear con peticiones directas
2. **Filtrado automático:** El instructor no puede ver disciplinas de otros instructores ni siquiera con filtros
3. **Endpoint especial:** `/mis-disciplinas/` es exclusivo para instructores y devuelve información adicional
4. **Errores claros:** Si un usuario intenta una acción no permitida, recibe un error 403 con mensaje descriptivo
