import tempfile
from io import BytesIO
from pathlib import Path
from django.contrib.auth.models import User

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Post


class VistasTest(TestCase):
    def test_inicio(self):
        response = self.client.get(reverse("inicio"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "posts/inicio.html")

    def test_acerca(self):
        response = self.client.get(reverse("acerca"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "posts/acerca.html")


class PublicacionesCRUDTest(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(
            username="usuario_prueba",
            password="clave_prueba123"
        )
        self.client.login(
            username="usuario_prueba",
            password="clave_prueba123"
        )

        self.datos_post = {
            "titulo": "Publicación de prueba",
            "contenido": "Contenido de prueba",
            "estado": "borrador",
        }

    def test_crear_post_sin_imagen(self):
        response = self.client.post(
            reverse("crear_post"),
            self.datos_post
        )

        self.assertEqual(Post.objects.count(), 1)
        post = Post.objects.first()
        self.assertEqual(post.titulo, "Publicación de prueba")
        self.assertEqual(post.autor, self.usuario)
        self.assertRedirects(
            response,
            reverse("detalle_post", kwargs={"post_id": post.id})
        )

    @override_settings(MEDIA_ROOT=tempfile.mkdtemp())
    def test_crear_post_con_imagen(self):
        buffer = BytesIO()
        Image.new("RGB", (1, 1), color="red").save(buffer, format="PNG")

        imagen = SimpleUploadedFile(
            "prueba.png",
            buffer.getvalue(),
            content_type="image/png",
        )

        datos = self.datos_post.copy()
        datos["imagen"] = imagen

        response = self.client.post(reverse("crear_post"), datos)

        self.assertEqual(Post.objects.count(), 1)
        self.assertTrue(Post.objects.first().imagen)
        self.assertEqual(response.status_code, 302)

    def test_editar_post(self):
        post = Post.objects.create(
            **self.datos_post,
            autor=self.usuario
        )

        datos_actualizados = self.datos_post.copy()
        datos_actualizados["titulo"] = "Título actualizado"

        response = self.client.post(
            reverse("editar_post", kwargs={"post_id": post.id}),
            datos_actualizados
        )

        post.refresh_from_db()

        self.assertEqual(post.titulo, "Título actualizado")
        self.assertRedirects(
            response,
            reverse("detalle_post", kwargs={"post_id": post.id})
        )

    def test_eliminar_post(self):
        post = Post.objects.create(
            **self.datos_post,
            autor=self.usuario
        )

        response = self.client.post(
            reverse("eliminar_post", kwargs={"post_id": post.id})
        )

        self.assertFalse(Post.objects.filter(id=post.id).exists())
        self.assertRedirects(response, reverse("lista_posts"))

    @override_settings(MEDIA_ROOT=tempfile.mkdtemp())
    def test_eliminar_post_elimina_imagen(self):
        buffer = BytesIO()
        Image.new("RGB", (1, 1), color="red").save(buffer, format="PNG")

        imagen = SimpleUploadedFile(
            "imagen_prueba.png",
            buffer.getvalue(),
            content_type="image/png",
        )

        datos = self.datos_post.copy()
        datos["imagen"] = imagen

        post = Post.objects.create(
            **datos,
            autor=self.usuario
        )
        ruta_imagen = Path(post.imagen.path)

        self.client.post(
            reverse("eliminar_post", kwargs={"post_id": post.id})
        )

        self.assertFalse(Post.objects.filter(id=post.id).exists())
        self.assertFalse(ruta_imagen.exists())

    def test_editar_post_elimina_imagen_anterior(self):
        with tempfile.TemporaryDirectory() as media_root, override_settings(MEDIA_ROOT=media_root):

            def crear_imagen(nombre):
                buffer = BytesIO()
                Image.new("RGB", (1, 1), color="red").save(buffer, format="PNG")
                return SimpleUploadedFile(
                    nombre,
                    buffer.getvalue(),
                    content_type="image/png",
                )

            post = Post.objects.create(
                titulo="Publicación de prueba",
                contenido="Contenido de prueba",
                autor=self.usuario,
                estado="borrador",
                imagen=crear_imagen("anterior.png"),
            )

            ruta_anterior = Path(post.imagen.path)

            datos = self.datos_post.copy()
            datos["imagen"] = crear_imagen("nuevo.png")

            response = self.client.post(
                reverse("editar_post", kwargs={"post_id": post.id}),
                datos
            )

            post.refresh_from_db()

            self.assertRedirects(
                response,
                reverse("detalle_post", kwargs={"post_id": post.id})
            )
            self.assertFalse(ruta_anterior.exists())
            self.assertTrue(Path(post.imagen.path).exists())


class AccesoAnonimoTest(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(
            username="autor_prueba",
            password="clave_prueba123"
        )
        self.post = Post.objects.create(
            titulo="Publicación de prueba",
            contenido="Contenido de prueba",
            autor=self.usuario,
            estado="publicado",
        )

    def test_anonimo_no_puede_crear_post(self):
        response = self.client.get(reverse("crear_post"))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('crear_post')}"
        )

    def test_anonimo_no_puede_editar_post(self):
        url = reverse("editar_post", kwargs={"post_id": self.post.id})
        response = self.client.get(url)

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={url}"
        )

    def test_anonimo_no_puede_eliminar_post(self):
        url = reverse("eliminar_post", kwargs={"post_id": self.post.id})
        response = self.client.get(url)

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={url}"
        )

    def test_anonimo_puede_ver_lista_posts(self):
        response = self.client.get(reverse("lista_posts"))

        self.assertEqual(response.status_code, 200)

    def test_anonimo_puede_ver_detalle_post(self):
        response = self.client.get(
            reverse("detalle_post", kwargs={"post_id": self.post.id})
        )

        self.assertEqual(response.status_code, 200)


class PermisosPublicacionTest(TestCase):
    def setUp(self):
        self.autor = User.objects.create_user(
            username="autor_prueba",
            password="clave_prueba123"
        )
        self.otro_usuario = User.objects.create_user(
            username="otro_usuario",
            password="clave_prueba123"
        )
        self.post = Post.objects.create(
            titulo="Publicación de prueba",
            contenido="Contenido de prueba",
            autor=self.autor,
            estado="publicado",
        )
        self.client.login(
            username="otro_usuario",
            password="clave_prueba123"
        )

    def test_otro_usuario_no_puede_editar_post(self):
        response = self.client.get(
            reverse("editar_post", kwargs={"post_id": self.post.id})
        )

        self.assertEqual(response.status_code, 404)

    def test_otro_usuario_no_puede_eliminar_post(self):
        response = self.client.post(
            reverse("eliminar_post", kwargs={"post_id": self.post.id})
        )

        self.assertEqual(response.status_code, 404)
        self.assertTrue(Post.objects.filter(id=self.post.id).exists())