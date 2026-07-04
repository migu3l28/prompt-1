from django.contrib import admin

from .models import Inquiry, Machine


@admin.register(Machine)
class MachineAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "status", "created_by")
    list_filter = ("category", "status", "condition")
    search_fields = ("name", "location", "created_by__username")


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "machine", "created_at")
    search_fields = ("full_name", "email", "machine__name")
