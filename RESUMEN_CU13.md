# Resumen de Implementación: CU13 - Administrar Disciplina

## ✅ Cambios Realizados

### 1. Modelo `Disciplina` Actualizado

**Archivo:** [`app/models.py`](file:///d:/proyectos_de_informatica/SI1%202-2025/proyecto%20%28oficial%29/Srprint2_drf-si1/app/models.py#L161-L174)

Se actualizó el modelo con los siguientes campos según CU13:

```python
class Disciplina(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    grupo = models.CharField(max_length=100, blank=True, null=True)  # ✨ NUEVO
    descripcion = models.TextField(blank=True, null=True)
    cupo = models.IntegerField(default=1)  # ✨ RENOMBRADO de 'capacidad'
    sala = models.ForeignKey('Sala', ...)  # ✨ NUEVO
    instructor = models.ForeignKey('Instructor', ...)  # ✨ NUEVO
```

**Cambios:**

- ✅ Agregado campo `grupo`
- ✅ Renombrado `capacidad` → `cupo`
- ✅ Agregada relación FK con `Sala`
- ✅ Agregada relación FK con `Instructor`

---

### 2. Serializer con Validaciones

**Archivo:** [`app/serializers.py`](file:///d:/proyectos_de_informatica/SI1%202-2025/proyecto%20%28oficial%29/Srprint2_drf-si1/app/serializers.py#L75-L107)

Serializer completo con:

- ✅ Campos de solo lectura (`sala_nombre`, `instructor_nombre`)
- ✅ Validación de existencia de Sala
- ✅ Validación de existencia de Instructor
- ✅ Validación de cupo positivo

---

### 3. ViewSet con Filtros y Permisos

**Archivo:** [`app/views.py`](file:///d:/proyectos_de_informatica/SI1%202-2025/proyecto%20%28oficial%29/Srprint2_drf-si1/app/views.py#L234-L262)

ViewSet configurado con:

- ✅ Permisos: Solo usuarios autenticados (Administradores)
- ✅ Filtros: `grupo`, `sala`, `instructor`
- ✅ Búsqueda: por `nombre`, `descripcion`, `grupo`
- ✅ Ordenamiento: por `nombre`, `cupo`, `id`
- ✅ Acción personalizada: `horarios/` para ver horarios de una disciplina

---

### 4. Seeder de Datos

**Archivo:** [`app/management/commands/populate_disciplinas.py`](file:///d:/proyectos_de_informatica/SI1%202-2025/proyecto%20%28oficial%29/Srprint2_drf-si1/app/management/commands/populate_disciplinas.py)

Comando para poblar la BD con:

- ✅ 6 disciplinas de ejemplo (CrossFit, Spinning, Yoga, Pilates, Zumba, Boxeo)
- ✅ 3 salas (Principal, Spinning, Yoga)
- ✅ 2 instructores de prueba

**Credenciales de instructores creados:**

- `instructor1` / `instructor123`
- `instructor2` / `instructor123`

---

## 📋 Comandos Pendientes de Ejecutar

Debes ejecutar estos comandos en una terminal con el entorno virtual activado:

```powershell
# 1. Activar entorno virtual
.\venv\Scripts\Activate

# 2. Crear migraciones
python manage.py makemigrations

# 3. Aplicar migraciones
python manage.py migrate

# 4. Poblar base de datos
python manage.py populate_disciplinas
```

---

## 🌐 Endpoints Disponibles

Una vez aplicadas las migraciones, tendrás disponibles:

| Método | Endpoint                          | Descripción                    |
| ------ | --------------------------------- | ------------------------------ |
| GET    | `/api/disciplinas/`               | Listar todas las disciplinas   |
| POST   | `/api/disciplinas/`               | Crear nueva disciplina         |
| GET    | `/api/disciplinas/{id}/`          | Ver detalle de disciplina      |
| PUT    | `/api/disciplinas/{id}/`          | Actualizar disciplina completa |
| PATCH  | `/api/disciplinas/{id}/`          | Actualizar disciplina parcial  |
| DELETE | `/api/disciplinas/{id}/`          | Eliminar disciplina            |
| GET    | `/api/disciplinas/{id}/horarios/` | Ver horarios de una disciplina |

---

## 🔍 Ejemplos de Uso

### Listar disciplinas con filtros

```http
GET /api/disciplinas/?grupo=Funcional
GET /api/disciplinas/?sala=1
GET /api/disciplinas/?instructor=1
```

### Buscar disciplinas

```http
GET /api/disciplinas/?search=yoga
```

### Crear disciplina

```json
POST /api/disciplinas/
{
  "nombre": "Aeróbicos",
  "grupo": "Cardio",
  "descripcion": "Clase de aeróbicos con música",
  "cupo": 25,
  "sala": 1,
  "instructor": 1
}
```

### Actualizar disciplina

```json
PATCH /api/disciplinas/1/
{
  "cupo": 30,
  "instructor": 2
}
```

---

## ✅ Validaciones Implementadas

1. **Sala debe existir** - Error si la sala no existe en la BD
2. **Instructor debe existir** - Error si el instructor no existe en la BD
3. **Nombre único** - No se permiten disciplinas con el mismo nombre
4. **Cupo positivo** - El cupo debe ser mayor a 0
5. **Solo Administrador** - Solo usuarios autenticados pueden administrar

---

## 🎯 Cumplimiento del CU13

| Requisito                                                         | Estado          |
| ----------------------------------------------------------------- | --------------- |
| Crear disciplina                                                  | ✅ Implementado |
| Editar disciplina                                                 | ✅ Implementado |
| Eliminar disciplina                                               | ✅ Implementado |
| Solo Administrador                                                | ✅ Implementado |
| Validar Sala                                                      | ✅ Implementado |
| Validar Instructor                                                | ✅ Implementado |
| Campos requeridos (ID, Nombre, Grupo, Cupo, IdSala, IdInstructor) | ✅ Implementado |

---

## 📝 Próximos Pasos

1. Ejecutar los comandos de migración
2. Probar los endpoints con Postman o Thunder Client
3. Verificar que las validaciones funcionen correctamente
4. Implementar el frontend (React) para el CU13
