from django.contrib import admin

from .models import GuestbookEntry


@admin.register(GuestbookEntry)
class GuestbookEntryAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "approved")
    list_filter = ("approved",)
    search_fields = ("full_name", "email", "text")
