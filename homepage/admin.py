from django.contrib import admin
from .models import Contact, Gallery


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ("title", "id")
    search_fields = ("title",)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "id")
    search_fields = ("first_name", "last_name", "email")
    readonly_fields = ("first_name", "last_name", "email", "context")
