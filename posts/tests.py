import tempfile
from io import BytesIO
from pathlib import Path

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
        self.datos_post = {
            "titulo": "Publicación de prueba",
            "contenido": "Contenido de prueba",
            "autor": "Autor de prueba",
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
        post = Post.objects.create(**self.datos_post)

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
        post = Post.objects.create(**self.datos_post)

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

        post = Post.objects.create(**datos)
        ruta_imagen = Path(post.imagen.path)

        self.client.post(
            reverse("eliminar_post", kwargs={"post_id": post.id})
        )

        self.assertFalse(Post.objects.filter(id=post.id).exists())
        self.assertFalse(ruta_imagen.exists())