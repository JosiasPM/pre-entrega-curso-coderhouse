from django.core.files.storage import default_storage
from django.shortcuts import render, redirect
from .forms import RegistroForm, UserForm, PerfilForm
from .models import Perfil
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.contrib import messages


def registro(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                usuario = form.save()
                Perfil.objects.create(user=usuario)
                
            messages.success(request, "Cuenta creada correctamente. Iniciá sesión.")    
            return redirect("login")
    else:
        form = RegistroForm()

    return render(request, "accounts/registro.html", {"form": form})

@login_required
def perfil(request):
    perfil, _ = Perfil.objects.get_or_create(user=request.user)
    return render(request, "accounts/perfil.html", {"perfil": perfil})

@login_required
def editar_perfil(request):
    perfil, _ = Perfil.objects.get_or_create(user=request.user)

    if request.method == "POST":
        avatar_anterior = perfil.avatar.name

        user_form = UserForm(request.POST, instance=request.user)
        perfil_form = PerfilForm(
            request.POST,
            request.FILES,
            instance=perfil
        )

        if user_form.is_valid() and perfil_form.is_valid():
            with transaction.atomic():
                user_form.save()
                perfil_actualizado = perfil_form.save()

            avatar_nuevo = perfil_actualizado.avatar.name

            if avatar_anterior and avatar_anterior != avatar_nuevo:
                avatar_en_uso = Perfil.objects.exclude(
                    pk=perfil_actualizado.pk
                ).filter(avatar=avatar_anterior).exists()

                if not avatar_en_uso:
                    default_storage.delete(avatar_anterior)

            messages.success(request, "Perfil actualizado correctamente.")
            return redirect("perfil")
    else:
        user_form = UserForm(instance=request.user)
        perfil_form = PerfilForm(instance=perfil)

    return render(
        request,
        "accounts/editar_perfil.html",
        {
            "user_form": user_form,
            "perfil_form": perfil_form,
        }
    )