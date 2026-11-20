from django.contrib import admin
from .models import Perfil


@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ("user", "nombre_completo", "link_web")
    search_fields = (
        "user__username",
        "user__first_name",
        "user__last_name",
        "user__email",
    )
    list_select_related = ("user",)

    @admin.display(description="Nombre completo")
    def nombre_completo(self, obj):
        return f"{obj.user.first_name} {obj.user.last_name}".strip()