# Blog Empresarial — Django

Aplicación web estilo blog desarrollada en Django como proyecto final del curso de Python.

---

## Requisitos

- Python 3.14
- Django 6.0.4

## Instalación

1. Clonar el repositorio
2. Crear entorno virtual: python -m venv venv
3. Activarlo (Windows): venv\Scripts\activate
4. Instalar dependencias: pip install -r requirements.txt
5. Aplicar migraciones: python manage.py migrate
6. Crear superusuario: python manage.py createsuperuser
7. Correr el servidor: python manage.py runserver

---

## Orden para probar las funcionalidades

### 1. Registro e inicio de sesión
Ir a: `http://127.0.0.1:8000/accounts/registro/`
Crear una cuenta nueva con username, email y contraseña.

### 2. Crear un Post
Ir a: `http://127.0.0.1:8000/pages/nuevo/`
Completar título, subtítulo, contenido y opcionalmente una imagen.

### 3. Ver listado de Posts
Ir a: `http://127.0.0.1:8000/pages/`
Usar el buscador para filtrar por título. Hacer clic en "Leer más" para ver el detalle.

### 4. Editar y eliminar Posts
Desde el listado o el detalle, usar los botones Editar y Eliminar (requiere estar logueado).

### 5. Perfil de usuario
Ir a: `http://127.0.0.1:8000/accounts/perfil/`
Ver datos del usuario, editar perfil con avatar y biografía, y cambiar contraseña.

### 6. Mensajería
Ir a: `http://127.0.0.1:8000/mensajeria/`
Enviar mensajes a otros usuarios registrados y ver los mensajes recibidos.

### 7. Panel de administración
Ir a: `http://127.0.0.1:8000/admin/`
Iniciar sesión con el superusuario. Gestionar Posts, Perfiles y Mensajes directamente.

### 8. About
Ir a: `http://127.0.0.1:8000/about/`
Vista con información del dueño del blog.

---

## Estructura del proyecto

blog_empresarial/
├── config/            → Configuración global del proyecto Django
├── blog/              → App principal: posts, home, about
│   ├── models.py      → Modelo Post
│   ├── views.py       → Vistas FBV y CBV
│   ├── urls.py        → Rutas con nombres
│   ├── forms.py       → Formulario de Post
│   └── templates/     → HTML con herencia de plantillas
├── accounts/          → App de autenticación y perfiles
│   ├── models.py      → Modelo Perfil
│   ├── views.py       → Login, logout, registro, perfil
│   ├── urls.py        → Rutas de autenticación
│   ├── forms.py       → Formularios de registro y perfil
│   └── templates/     → Templates de autenticación
├── mensajeria/        → App de mensajería entre usuarios
│   ├── models.py      → Modelo Mensaje
│   ├── views.py       → Bandeja, ver y enviar mensajes
│   ├── urls.py        → Rutas de mensajería
│   ├── forms.py       → Formulario de mensaje
│   └── templates/     → Templates de mensajería
├── manage.py
├── requirements.txt
└── README.md

---

## Funcionalidades implementadas

- Herencia de templates con `base.html`
- Vistas basadas en clase (ListView, DetailView, UpdateView, DeleteView)
- Mixin de autenticación (LoginRequiredMixin) en CBV
- Decorador `@login_required` en vistas FBV
- Modelo principal Post con CKEditor, ImageField y DateField
- Sistema de autenticación completo: registro, login, logout
- Perfil de usuario con avatar, biografía y cambio de contraseña
- Mensajería entre usuarios con estado leído/no leído
- Panel de administración con los tres modelos registrados
- Zona horaria configurada para Ciudad de México