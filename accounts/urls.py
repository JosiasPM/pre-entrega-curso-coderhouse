from django.urls import path
from django.contrib.auth.views import (
    LoginView,
    LogoutView,
    PasswordChangeView,
    PasswordChangeDoneView,
)
from django.contrib.auth.decorators import login_required
from . import views
from django.urls import reverse_lazy


urlpatterns = [
    path("registro/", views.registro, name="registro"),
    path(
        "login/",
        LoginView.as_view(
            template_name="accounts/login.html",
            redirect_authenticated_user=True
        ),
        name="login"
    ),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("perfil/", views.perfil, name="perfil"),
    path("perfil/editar/", views.editar_perfil, name="editar_perfil"),
    path(
        "password/cambiar/",
        login_required(PasswordChangeView.as_view(
            template_name="accounts/password_change.html",
            success_url=reverse_lazy("password_change_done")
        )),
        name="password_change",
    ),
    path(
        "password/cambiada/",
        login_required(PasswordChangeDoneView.as_view(
            template_name="accounts/password_change_done.html"
        )),
        name="password_change_done",
    ),
]