# Blog Django

## Descripción

Blog creado con Django como parte de la entrega final del curso de Python. Incluye el proyecto `blog_project` y las aplicaciones `posts` y `accounts`, con templates HTML, herencia de plantillas, archivos estáticos (CSS), modelos, panel de administración, operaciones CRUD para publicaciones y sistema de autenticación de usuarios.

**Requisito:** Python 3.12 o posterior, compatible con Django 6.1.2.

## Tecnologías utilizadas

- Python 3.12 o superior
- Django 6.1.2
- SQLite
- Pillow (manejo de imágenes)
- python-dotenv (variables de entorno)
- HTML y CSS

## Funcionalidades principales

- Listado y detalle de publicaciones (públicos).
- Crear, editar y eliminar publicaciones desde la web (solo usuarios autenticados, y solo el autor puede editar o eliminar las suyas).
- Imagen opcional en cada publicación.
- Registro, inicio y cierre de sesión.
- Perfil de usuario editable, con avatar, biografía y enlace web.
- Cambio de contraseña.
- Panel de administración de Django.

## Instalación

1. Clonar el repositorio de GitHub:

   `git clone https://github.com/JosiasPM/pre-entrega-curso-coderhouse.git`

2. Entrar en la carpeta del proyecto:

   `cd pre-entrega-curso-coderhouse`

3. Crear un entorno virtual:

   `python -m venv .venv`

4. Activar el entorno virtual:

   **Windows PowerShell:**

   `.venv\Scripts\Activate.ps1`

   **Linux/macOS:**

   `source .venv/bin/activate`

5. Instalar las dependencias:

   `python -m pip install -r requirements.txt`

## Variables de entorno

Copiar `.env.example` a `.env` y completar los valores correspondientes.

**Windows PowerShell:**

`Copy-Item .env.example .env`

**Linux/macOS:**

`cp .env.example .env`

El archivo `.env` contiene la configuración local del proyecto y no debe subirse al repositorio.

El archivo `.env` es obligatorio para ejecutar el proyecto, ya que contiene la variable `SECRET_KEY`. Si no existe o no contiene una clave, Django detendrá la inicialización del proyecto con un error. Esto también afecta a los comandos de administración, incluidas las pruebas automatizadas.

Para realizar pruebas locales, se puede dejar el valor de ejemplo de `SECRET_KEY` incluido en `.env.example`.

## Base de datos

Las migraciones ya están incluidas en el repositorio. Para crear la base de datos:

`python manage.py migrate`

## Panel de administración

Para acceder al panel administrativo, primero creá un superusuario:

`python manage.py createsuperuser`

Luego ingresá desde el navegador a:

http://127.0.0.1:8000/admin/

## Ejecución

Iniciar el servidor con:

`python manage.py runserver`

Abrir en el navegador:

http://127.0.0.1:8000/

## Cómo probar el proyecto desde cero

1. Registrá un usuario en `/accounts/registro/` e iniciá sesión.
2. Creá una publicación en `/posts/crear/` (con y sin imagen).
3. Editala y eliminala desde el detalle.
4. Cerrá sesión y verificá que `/posts/crear/` te redirige al login.
5. Opcional: creá un superusuario para entrar a `/admin/`.

## Aplicaciones

El proyecto contiene dos aplicaciones:

- `posts`: gestión de publicaciones del blog.
- `accounts`: registro, autenticación y gestión de perfiles de usuarios.

## Páginas disponibles

- Inicio: http://127.0.0.1:8000/
- Acerca de: http://127.0.0.1:8000/acerca/
- Posts: http://127.0.0.1:8000/posts/
- Administración: http://127.0.0.1:8000/admin/

La página Posts muestra todas las publicaciones, independientemente de su estado (Borrador, Publicado o Archivado), ordenadas desde la más reciente.

## Capturas de pantalla

### Inicio de sesión

![Login](docs/login.png)

### Registro de usuarios

![Registro](docs/registro.png)

### Perfil de usuario

![Perfil](docs/perfil.png)

## Operaciones CRUD

La aplicación permite realizar las siguientes operaciones sobre las publicaciones:

- **Crear:** permite registrar una nueva publicación.
- **Leer:** permite consultar el listado y el detalle de cada publicación.
- **Actualizar:** permite modificar los datos de una publicación existente.
- **Eliminar:** permite eliminar una publicación mediante una pantalla de confirmación.

El listado de publicaciones (`/posts/`) y el detalle de cada publicación (`/posts/<id>/`) son públicos y pueden consultarse sin iniciar sesión. Las operaciones de creación, edición y eliminación requieren autenticación.

Las rutas de detalle, edición y eliminación identifican cada publicación mediante su ID numérico (`post_id`).

## Autenticación y usuarios

El proyecto incorpora un sistema de autenticación mediante las herramientas de Django.

Las funcionalidades disponibles son:

- **Registro:** permite crear una cuenta mediante un nombre de usuario, correo electrónico y contraseña.
- **Inicio de sesión:** permite acceder utilizando las credenciales registradas.
- **Cierre de sesión:** permite finalizar la sesión del usuario.
- **Perfil:** cada usuario dispone de un perfil asociado a su cuenta.
- **Edición del perfil:** permite modificar el nombre, apellido, correo electrónico, biografía, avatar y enlace web.

El perfil se crea automáticamente desde la vista de registro al crear una nueva cuenta.

### Uso del sistema

1. **Registrarse:** acceder a `/accounts/registro/`, completar el nombre de usuario, correo electrónico y contraseña, y enviar el formulario.
2. **Iniciar sesión:** acceder a `/accounts/login/` e ingresar las credenciales de la cuenta creada.
3. **Consultar el perfil:** una vez iniciada la sesión, seleccionar "Mi perfil" en el menú de navegación.
4. **Editar el perfil:** desde el perfil, seleccionar "Editar perfil" para modificar el nombre, apellido, correo electrónico, biografía, avatar o enlace web.
5. **Cambiar contraseña:** desde el perfil, seleccionar "Cambiar contraseña" e ingresar la contraseña actual y la nueva.
6. **Cerrar sesión:** seleccionar "Cerrar sesión" en el menú de navegación.

Las rutas principales son:

- Registro: `/accounts/registro/`
- Inicio de sesión: `/accounts/login/`
- Cierre de sesión: `/accounts/logout/`
- Perfil: `/accounts/perfil/`
- Edición del perfil: `/accounts/perfil/editar/`
- Cambio de contraseña: `/accounts/password/cambiar/`
- Confirmación del cambio de contraseña: `/accounts/password/cambiada/`

Al registrarse o actualizar el perfil, el sistema muestra un mensaje de confirmación.

Si un usuario no tiene un perfil asociado, este se crea automáticamente al acceder a las vistas de perfil o edición.

## Modelo de perfil

La aplicación `accounts` incorpora el modelo `Perfil`, relacionado con el modelo `User` de Django mediante una relación uno a uno (`OneToOneField`).

El perfil contiene los siguientes campos:

- `biografia`: texto opcional con información del usuario.
- `avatar`: imagen de perfil opcional.
- `link_web`: enlace a un sitio web opcional.

Los perfiles pueden administrarse desde el panel de administración de Django.

## Protección de publicaciones

Las operaciones de creación, edición y eliminación de publicaciones requieren que el usuario haya iniciado sesión.

El autor de cada publicación se asigna automáticamente al usuario que la crea. Cada usuario puede editar o eliminar únicamente sus propias publicaciones.

Al eliminar un usuario, sus publicaciones asociadas también se eliminan (`on_delete=CASCADE`).

Las vistas correspondientes utilizan el decorador `@login_required` para exigir autenticación y verifican que el usuario sea el autor de la publicación para permitir su edición o eliminación.

Las siguientes rutas requieren que el usuario haya iniciado sesión:

- Crear publicación: `/posts/crear/`
- Editar publicación: `/posts/<id>/editar/`
- Eliminar publicación: `/posts/<id>/eliminar/`
- Consultar perfil: `/accounts/perfil/`
- Editar perfil: `/accounts/perfil/editar/`
- Cambiar contraseña: `/accounts/password/cambiar/`
- Confirmación del cambio de contraseña: `/accounts/password/cambiada/`

Si un usuario no autenticado intenta acceder a una ruta protegida, Django lo redirige al inicio de sesión (`/accounts/login/`) y conserva la ruta solicitada mediante el parámetro `next`, para que pueda acceder a ella después de iniciar sesión.

## Pruebas automatizadas

El proyecto incluye pruebas automatizadas para verificar el funcionamiento de las aplicaciones `posts` y `accounts`.

Se comprueban, entre otras funcionalidades:

- Registro de usuarios y creación de perfiles.
- Inicio y cierre de sesión.
- Edición del perfil y carga de avatares.
- Cambio de contraseña.
- Protección de las operaciones de creación, edición y eliminación de publicaciones.
- Acceso público al listado y detalle de publicaciones.
- Validación de correo electrónico único en el registro y en la edición del perfil.
- Edición de nombre, apellido y correo electrónico.
- Eliminación del avatar anterior al subir uno nuevo.
- Eliminación de la imagen anterior de una publicación al editarla.
- Acceso denegado al perfil y a su edición para usuarios anónimos.
- Restricción de edición y eliminación de publicaciones a su autor.

Para ejecutar todas las pruebas:

`python manage.py test`

Para ejecutar las pruebas de una aplicación específica:

`python manage.py test accounts`

`python manage.py test posts`

## Gestión de imágenes

Las publicaciones permiten adjuntar imágenes al crearlas o editarlas.

Las imágenes se almacenan en la carpeta `media/posts/`. La configuración de archivos multimedia utiliza `MEDIA_URL` y `MEDIA_ROOT`.

Los avatares de usuario se almacenan en `media/avatares/`.

El modelo `Perfil` utiliza el campo `ImageField` con `upload_to='avatares/'` para guardar los archivos.

En `blog_project/settings.py` se configura:

- `MEDIA_URL = '/media/'`: define la URL utilizada para acceder a los archivos multimedia.
- `MEDIA_ROOT = BASE_DIR / 'media'`: define la carpeta donde se almacenan físicamente.

La carpeta `media/` está incluida en `.gitignore`, por lo que las imágenes subidas no se incluyen en el repositorio. Django crea las carpetas necesarias automáticamente al guardar la primera imagen.

La base de datos `db.sqlite3` también está excluida del repositorio. Al clonar el proyecto, se debe ejecutar `python manage.py migrate` y crear nuevamente los usuarios y publicaciones necesarios para probarlo. Los avatares y las imágenes de publicaciones deben cargarse nuevamente desde el sistema.

Para mostrar las imágenes durante el desarrollo, Django utiliza la configuración correspondiente en `blog_project/urls.py`.

Los campos de imagen son opcionales. Si una publicación o un perfil no tiene una imagen adjunta, se muestran igualmente.

Para probar esta funcionalidad:

1. Con el servidor en ejecución, acceder a la sección Posts o al perfil del usuario.
2. Seleccionar la opción correspondiente para crear o editar.
3. Seleccionar una imagen.
4. Guardar los cambios y comprobar que la imagen se visualiza correctamente.

## Dependencias

El proyecto utiliza Django, Pillow y python-dotenv.

- **Django:** framework utilizado para desarrollar la aplicación.
- **Pillow:** dependencia necesaria para gestionar los archivos de imagen.
- **python-dotenv:** permite cargar las variables de entorno definidas en el archivo `.env`.

Todas las dependencias se encuentran especificadas en `requirements.txt`.

## Estructura de las aplicaciones

**Aplicación `posts`:**

- `posts/models.py`: modelo Post.
- `posts/forms.py`: formulario para crear y editar publicaciones.
- `posts/admin.py`: configuración del panel de administración.
- `posts/views.py`: vistas de la aplicación.
- `posts/urls.py`: rutas de la aplicación.
- `posts/migrations/`: migraciones de la base de datos.
- `posts/templates/posts/`: templates HTML.
- `posts/static/posts/css/`: archivo de estilos (`estilos.css`).

**Aplicación `accounts`:**

- `accounts/models.py`: modelo Perfil.
- `accounts/forms.py`: formularios de registro y edición del perfil.
- `accounts/admin.py`: configuración del panel de administración.
- `accounts/views.py`: vistas de registro y gestión de perfiles.
- `accounts/urls.py`: rutas de autenticación y perfiles.
- `accounts/migrations/`: migraciones de la base de datos.
- `accounts/templates/accounts/`: templates de inicio de sesión, registro, perfil, edición del perfil y cambio de contraseña (incluida su confirmación).

**Archivos del proyecto:**

- `blog_project/settings.py`: configuración general del proyecto.
- `blog_project/urls.py`: rutas principales.
- `requirements.txt`: dependencias del proyecto.
- `.env.example`: ejemplo de configuración de variables de entorno.

## Autor

Josias Peralta

GitHub: https://github.com/JosiasPM

Proyecto desarrollado como entrega final del curso de Python.