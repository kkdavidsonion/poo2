from django.contrib import admin
from .models import Appointment, Donation, Need, Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "organization_name", "city", "verified")
    list_filter = ("role", "verified")
    search_fields = ("user__username", "organization_name", "city")


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "donor", "institution", "city", "status", "created_at")
    list_filter = ("category", "status", "city")
    search_fields = ("title", "donor__username", "city")


@admin.register(Need)
class NeedAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "institution", "active", "created_at")
    list_filter = ("category", "active")
    search_fields = ("title", "institution__username")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("donation", "scheduled_for", "location", "updated_at")
    search_fields = ("donation__title", "location")
