import tempfile
from io import BytesIO

from PIL import Image

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Perfil

from pathlib import Path


class RegistroTest(TestCase):
    def test_registro_crea_usuario_y_perfil(self):
        datos = {
            "username": "usuario_prueba",
            "email": "prueba@example.com",
            "password1": "ClaveSegura123!",
            "password2": "ClaveSegura123!",
        }

        response = self.client.post(reverse("registro"), datos)

        self.assertRedirects(response, reverse("login"))
        self.assertTrue(User.objects.filter(username="usuario_prueba").exists())

        usuario = User.objects.get(username="usuario_prueba")
        self.assertTrue(Perfil.objects.filter(user=usuario).exists())


class AutenticacionTest(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(
            username="usuario_prueba",
            password="ClaveSegura123!"
        )

    def test_login_correcto(self):
        response = self.client.post(
            reverse("login"),
            {
                "username": "usuario_prueba",
                "password": "ClaveSegura123!",
            }
        )

        self.assertRedirects(response, reverse("perfil"))

    def test_logout(self):
        self.client.login(
            username="usuario_prueba",
            password="ClaveSegura123!"
        )

        response = self.client.post(reverse("logout"))

        self.assertRedirects(response, reverse("lista_posts"))

    def test_menu_muestra_opciones_segun_autenticacion(self):
        response = self.client.get(reverse("inicio"))
        self.assertContains(response, "Iniciar sesión")
        self.assertContains(response, "Registrarse")

        self.client.login(
            username="usuario_prueba",
            password="ClaveSegura123!"
        )

        response = self.client.get(reverse("inicio"))
        self.assertContains(response, "Hola, usuario_prueba")
        self.assertContains(response, "Mi perfil")
        self.assertContains(response, "Cerrar sesión")


class PerfilTest(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(
            username="usuario_prueba",
            password="ClaveSegura123!"
        )
        self.client.login(
            username="usuario_prueba",
            password="ClaveSegura123!"
        )

    def test_perfil_se_crea_si_no_existe(self):
        response = self.client.get(reverse("perfil"))

        self.assertEqual(response.status_code, 200)
        self.assertTrue(Perfil.objects.filter(user=self.usuario).exists())

    @override_settings(MEDIA_ROOT=tempfile.mkdtemp())
    def test_editar_perfil_con_avatar(self):
        buffer = BytesIO()
        Image.new("RGB", (1, 1), color="red").save(buffer, format="PNG")

        avatar = SimpleUploadedFile(
            "avatar.png",
            buffer.getvalue(),
            content_type="image/png",
        )

        response = self.client.post(
            reverse("editar_perfil"),
            {
                "first_name": "Juan",
                "last_name": "Pérez",
                "email": "juan@example.com",
                "biografia": "Mi biografía de prueba",
                "link_web": "https://example.com",
                "avatar": avatar,
            }
        )

        perfil = Perfil.objects.get(user=self.usuario)

        self.assertRedirects(response, reverse("perfil"))
        self.assertEqual(perfil.biografia, "Mi biografía de prueba")
        self.assertTrue(perfil.avatar)

    def test_cambiar_contrasena(self):
        response = self.client.post(
            reverse("password_change"),
            {
                "old_password": "ClaveSegura123!",
                "new_password1": "NuevaClaveSegura456!",
                "new_password2": "NuevaClaveSegura456!",
            }
        )

        self.assertRedirects(response, reverse("password_change_done"))

        self.usuario.refresh_from_db()
        self.assertTrue(self.usuario.check_password("NuevaClaveSegura456!"))

    def test_editar_nombre_apellido_y_email(self):
        response = self.client.post(
            reverse("editar_perfil"),
            {
                "first_name": "Juan",
                "last_name": "Pérez",
                "email": "juan@example.com",
                "biografia": "Mi biografía",
                "link_web": "",
            }
        )

        self.usuario.refresh_from_db()

        self.assertRedirects(response, reverse("perfil"))
        self.assertEqual(self.usuario.first_name, "Juan")
        self.assertEqual(self.usuario.last_name, "Pérez")
        self.assertEqual(self.usuario.email, "juan@example.com")
    
    def test_editar_perfil_rechaza_email_duplicado(self):
        User.objects.create_user(
            username="otro_usuario",
            email="ocupado@example.com",
            password="ClaveSegura123!"
        )

        response = self.client.post(
            reverse("editar_perfil"),
            {
                "first_name": "Juan",
                "last_name": "Pérez",
                "email": "ocupado@example.com",
                "biografia": "",
                "link_web": "",
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("email", response.context["user_form"].errors)

    def test_editar_perfil_elimina_avatar_anterior(self):
        with tempfile.TemporaryDirectory() as media_root, override_settings(MEDIA_ROOT=media_root):

            def crear_imagen(nombre):
                buffer = BytesIO()
                Image.new("RGB", (1, 1), color="red").save(buffer, format="PNG")
                return SimpleUploadedFile(
                    nombre,
                    buffer.getvalue(),
                    content_type="image/png",
                )

            perfil = Perfil.objects.create(
                user=self.usuario,
                avatar=crear_imagen("anterior.png")
            )

            ruta_anterior = Path(perfil.avatar.path)

            response = self.client.post(
                reverse("editar_perfil"),
                {
                    "first_name": "Juan",
                    "last_name": "Pérez",
                    "email": "juan@example.com",
                    "biografia": "Mi biografía",
                    "link_web": "",
                    "avatar": crear_imagen("nuevo.png"),
                }
            )

            perfil.refresh_from_db()

            self.assertRedirects(response, reverse("perfil"))
            self.assertFalse(ruta_anterior.exists())
            self.assertTrue(Path(perfil.avatar.path).exists())


class AccesoAnonimoPerfilTest(TestCase):
    def test_anonimo_no_puede_acceder_al_perfil(self):
        url = reverse("perfil")
        response = self.client.get(url)

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={url}"
        )

    def test_anonimo_no_puede_editar_perfil(self):
        url = reverse("editar_perfil")
        response = self.client.get(url)

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={url}"
        )