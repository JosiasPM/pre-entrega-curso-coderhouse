# Blog Django

## Descripción

Blog creado con Django como parte de la Preentrega 10 del curso de Python. Incluye el proyecto `blog_project` y la aplicación `posts`, con templates HTML, herencia de plantillas, archivos estáticos (CSS), modelos, panel de administración y operaciones CRUD para publicaciones.

**Requisito:** Python 3.12 o posterior, compatible con Django 6.1.2.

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

## Compatibilidad de Python y Django

El proyecto utiliza Django 6.1.2 y requiere Python 3.12 o posterior.

Si se utiliza una versión anterior de Python, se debe utilizar una versión de Django compatible con esa versión de Python. Para ello, actualizar el pin de Django en `requirements.txt` y volver a instalar las dependencias.

## Base de datos

Aplicar las migraciones:

`python manage.py migrate`

## Panel de administración

Crear un superusuario:

`python manage.py createsuperuser`

Iniciar el servidor:

`python manage.py runserver`

Acceder al panel de administración:

http://127.0.0.1:8000/admin/

Desde el panel se pueden crear, editar y administrar publicaciones.

La base de datos SQLite (`db.sqlite3`) se mantiene de forma local y no se incluye en el repositorio. La base de datos puede recrearse ejecutando las migraciones del proyecto.

## Ejecución

Iniciar el servidor con:

`python manage.py runserver`

Abrir en el navegador:

http://127.0.0.1:8000/

## Aplicación principal

La aplicación principal creada es `posts`.

## Páginas disponibles

- Inicio: http://127.0.0.1:8000/
- Acerca de: http://127.0.0.1:8000/acerca/
- Posts: http://127.0.0.1:8000/posts/
- Administración: http://127.0.0.1:8000/admin/

La página Posts muestra todas las publicaciones, independientemente de su estado (Borrador, Publicado o Archivado), ordenadas desde la más reciente.

## Operaciones CRUD

La aplicación permite realizar las siguientes operaciones sobre las publicaciones:

- **Crear:** permite registrar una nueva publicación.
- **Leer:** permite consultar el listado y el detalle de cada publicación.
- **Actualizar:** permite modificar los datos de una publicación existente.
- **Eliminar:** permite eliminar una publicación mediante una pantalla de confirmación.

Las rutas de detalle, edición y eliminación identifican cada publicación mediante su ID numérico (`post_id`).

## Gestión de imágenes

Las publicaciones permiten adjuntar imágenes al crearlas o editarlas.

Las imágenes se almacenan en la carpeta `media/posts/`. La configuración de archivos multimedia utiliza `MEDIA_URL` y `MEDIA_ROOT`.

La carpeta `media/` está incluida en `.gitignore`, por lo que las imágenes subidas no se incluyen en el repositorio. Django crea las carpetas necesarias automáticamente al guardar la primera imagen.

Para mostrar las imágenes durante el desarrollo, Django utiliza la configuración correspondiente en `blog_project/urls.py`.

El campo de imagen es opcional. Si una publicación no tiene una imagen adjunta, el detalle se muestra igualmente.

Para probar esta funcionalidad:

1. Iniciar el servidor con `python manage.py runserver`.
2. Acceder a la sección Posts.
3. Seleccionar Crear publicación.
4. Completar los campos y seleccionar una imagen.
5. Guardar la publicación y comprobar que la imagen se visualiza en su página de detalle.

## Dependencias

El proyecto utiliza Django, Pillow y python-dotenv.

- **Django:** framework utilizado para desarrollar la aplicación.
- **Pillow:** dependencia necesaria para gestionar los archivos de imagen.
- **python-dotenv:** permite cargar las variables de entorno definidas en el archivo `.env`.

Todas las dependencias se encuentran especificadas en `requirements.txt`.

## Estructura de la app posts

- `posts/models.py`: modelo Post.
- `posts/forms.py`: formulario para crear y editar publicaciones.
- `posts/admin.py`: configuración del panel de administración.
- `posts/views.py`: vistas de la aplicación.
- `posts/urls.py`: rutas de la aplicación.
- `posts/migrations/`: migraciones de la base de datos.
- `posts/templates/posts/`: templates HTML (`base.html`, `inicio.html`, `acerca.html`, `lista_posts.html`, `detalle_post.html`, `post_form.html`, `post_confirm_delete.html`).
- `posts/static/posts/css/`: archivo de estilos (`estilos.css`).
- `media/posts/`: imágenes subidas a las publicaciones.