# Requerimiento de Software
## Sistema de Información para Gestión de Tickets de Soporte Técnico

---

## 1. Objetivo General

Desarrollar un sistema de información web, responsivo (compatible con dispositivos móviles, tablets y escritorio), que permita la gestión completa del ciclo de vida de un ticket de soporte técnico: desde su creación por parte del usuario solicitante, pasando por la validación y escalamiento de un administrador, hasta la atención y cierre por parte de un técnico de segundo nivel.

## 2. Alcance

El sistema deberá permitir el registro, seguimiento, escalamiento, resolución, cierre y calificación de tickets de soporte técnico, con control de acceso basado en roles (RBAC) y trazabilidad completa de cada caso.

## 3. Actores del Sistema (Roles)

| Rol | Descripción | Responsabilidades principales |
|---|---|---|
| **Usuario Solicitante** | Persona que reporta un problema o requerimiento técnico | - Crear el ticket (descripción, categoría, prioridad, adjuntos)<br>- Consultar el estado de sus tickets<br>- Recibir notificación de resolución<br>- Calificar la atención recibida al cierre del caso |
| **Administrador / Soporte Nivel 1** | Encargado de la validación inicial y triage | - Revisar tickets nuevos<br>- Validar que la información esté completa<br>- Resolver directamente si es un caso simple<br>- Escalar a Nivel 2 si requiere mayor conocimiento técnico<br>- Asignar prioridad/categoría definitiva |
| **Soporte Nivel 2 (Especialista)** | Encargado de casos escalados | - Atender los tickets escalados<br>- Documentar la solución aplicada<br>- Cerrar el caso<br>- Notificar al usuario solicitante que el caso fue resuelto |

## 4. Requerimientos Funcionales (RF)

| # | Requerimiento |
|---|---|
| RF-01 | El sistema debe permitir el registro y autenticación de usuarios con roles diferenciados (Solicitante, Administrador, Nivel 2) |
| RF-02 | El usuario Solicitante debe poder crear un ticket con: título, descripción, categoría, prioridad y adjuntos opcionales (imagen/archivo) |
| RF-03 | El sistema debe generar un número de caso único (ID de ticket) de forma automática |
| RF-04 | El Administrador debe poder visualizar todos los tickets en estado "Nuevo" o "Pendiente de validación" |
| RF-05 | El Administrador debe poder validar, rechazar (con justificación) o escalar un ticket a Nivel 2 |
| RF-06 | El Administrador debe poder resolver directamente tickets que no requieran escalamiento |
| RF-07 | El Nivel 2 debe poder visualizar únicamente los tickets que le han sido escalados/asignados |
| RF-08 | El Nivel 2 debe poder registrar la solución aplicada y cerrar el ticket |
| RF-09 | El sistema debe manejar un flujo de estados: `Abierto → En validación → Escalado → En atención N2 → Resuelto → Cerrado → Calificado` |
| RF-10 | Al cerrarse un ticket, el sistema debe notificar (correo o notificación interna) al usuario Solicitante |
| RF-11 | El usuario Solicitante debe poder calificar el servicio recibido (ej. escala de 1 a 5 + comentario) una vez cerrado el caso |
| RF-12 | El sistema debe mantener una bitácora/historial de cada ticket (quién hizo qué y cuándo) |
| RF-13 | Cada rol debe tener un dashboard con métricas relevantes (tickets abiertos, tiempo promedio de resolución, calificación promedio, etc.) |
| RF-14 | El sistema debe permitir filtrar y buscar tickets por estado, categoría, fecha, prioridad o usuario |
| RF-15 | El sistema debe permitir la generación de reportes básicos (Excel/PDF) de tickets por periodo |

## 5. Requerimientos No Funcionales (RNF)

| # | Requerimiento |
|---|---|
| RNF-01 | La interfaz debe ser **responsiva** (diseño adaptable a móvil, tablet y escritorio) |
| RNF-02 | Las contraseñas deben almacenarse cifradas (hash, ej. bcrypt) |
| RNF-03 | El sistema debe usar autenticación segura basada en tokens (JWT) o sesiones seguras |
| RNF-04 | El sistema debe registrar logs de auditoría de acciones críticas |
| RNF-05 | El tiempo de respuesta de las operaciones CRUD no debe superar los 2-3 segundos bajo condiciones normales |
| RNF-06 | El sistema debe ser desplegable en contenedores (Docker) para facilitar portabilidad |
| RNF-07 | El código debe seguir buenas prácticas de seguridad (validación de entradas, protección contra inyección SQL, XSS, CSRF) |
| RNF-08 | El sistema debe permitir el crecimiento futuro (arquitectura modular/escalable) |

---

## 6. Recomendación de Tecnologías (stack en Python)

Dado que buscas una interfaz web responsiva y ya vienes trabajando hacia un perfil DevSecOps, aquí tienes dos rutas posibles. Ambas son 100% Python en el backend:

### Opción A — Más rápida de construir (recomendada para un MVP académico)
| Capa | Tecnología | Por qué |
|---|---|---|
| Backend + Frontend | **Django** | Trae autenticación, panel de administración y ORM ya integrados. Con el sistema de roles de Django (`Groups` y `Permissions`) modelas tus 3 actores rápido |
| Plantillas/Frontend | **Django Templates + Bootstrap 5** (o Tailwind) | Bootstrap te da responsividad "gratis" con clases predefinidas, sin necesidad de aprender un framework JS aparte |
| Base de datos | **PostgreSQL** (producción) / **SQLite** (desarrollo) | Django lo soporta nativamente |
| Notificaciones | Django `send_mail` (SMTP) | Suficiente para notificar cierre/escalamiento |

### Opción B — Alineada con tu ruta DevSecOps (API + frontend separado)
| Capa | Tecnología | Por qué |
|---|---|---|
| Backend (API REST) | **FastAPI** | Ya la tienes como meta en tu roadmap; es rápida, moderna y con buena documentación automática (Swagger) |
| ORM | **SQLAlchemy** + **Alembic** (migraciones) | Estándar de facto con FastAPI |
| Autenticación | **JWT** (`python-jose` o `fastapi-users`) | Control de roles vía scopes/claims |
| Base de datos | **PostgreSQL** | Robusta y gratuita |
| Frontend | **HTML + Bootstrap/Tailwind + JS vanilla** (o Jinja2 si prefieres no separar frontend), o **React/Vue** si luego quieres reforzar frontend | Bootstrap/Tailwind asegura la responsividad sin curva de aprendizaje alta |
| Contenerización | **Docker + Docker Compose** | Ya está en tu plan de estudio, y aquí lo aplicas en un proyecto real |
| Seguridad | **Bandit** (análisis estático) + validación con **Pydantic** | Refuerza tu perfil DevSecOps directamente en este proyecto |

**Mi recomendación concreta:** si el objetivo es entregar algo funcional pronto (ej. para una materia o portafolio), usa **Django**. Si el objetivo es que el proyecto te sirva como pieza de portafolio DevSecOps (API + Docker + buenas prácticas de seguridad), usa **FastAPI + PostgreSQL + Docker**, que además refuerza directamente las herramientas de tu roadmap actual.

## 7. Estimación de Tiempo

Trabajando de forma individual, part-time (como estudiante, ~10-12 horas semanales):

| Fase | Contenido | Duración estimada |
|---|---|---|
| 1. Análisis y diseño | Modelado de datos, diagrama de estados, wireframes | 1 semana |
| 2. Autenticación y roles | Login, registro, RBAC de los 3 actores | 1 - 1.5 semanas |
| 3. CRUD de tickets | Crear, listar, filtrar, ver detalle | 1.5 semanas |
| 4. Flujo de estados y escalamiento | Validación, escalamiento, resolución, cierre | 1.5 - 2 semanas |
| 5. Calificación y notificaciones | Encuesta de satisfacción + notificaciones | 0.5 - 1 semana |
| 6. Responsividad y pulido UI | Ajustes Bootstrap/Tailwind en todas las vistas | 1 semana |
| 7. Pruebas y despliegue (Docker) | Pruebas funcionales + contenerización | 1 semana |

**Total estimado: 7 a 9 semanas** (aprox. 2 meses) para un MVP funcional y presentable. Si dedicas más horas semanales (proyecto de tiempo completo tipo sprint), podría bajar a 3-4 semanas.

---

¿Quieres que te arme el modelo de datos (entidades y relaciones) y el diagrama de flujo de estados del ticket como siguiente paso?
