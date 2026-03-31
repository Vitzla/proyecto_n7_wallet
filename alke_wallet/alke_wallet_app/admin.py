from django.contrib import admin
from .models import Compra, Transferencia


@admin.register(Compra)
class CompraAdmin(admin.ModelAdmin):
    list_display = ("id", "wallet", "comercio",
                    "monto", "estado", "created_at")
    list_filter = ("estado", "created_at")
    search_fields = ("wallet__usuario__username", "comercio")
    ordering = ("-created_at",)


@admin.register(Transferencia)
class TransferenciaAdmin(admin.ModelAdmin):
    list_display = ("id", "wallet", "beneficiario",
                    "monto", "estado", "created_at")
    list_filter = ("estado", "created_at")
    search_fields = ("wallet__usuario__username", "beneficiario__alias")
    ordering = ("-created_at",)
