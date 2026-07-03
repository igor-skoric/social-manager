from django.contrib import admin

from .models import Company, Membership


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "owner", "currency", "timezone", "is_active", "created_at")
    list_filter = ("is_active", "currency", "country")
    search_fields = ("name", "slug", "owner__email")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("created_at", "updated_at")


@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):
    list_display = ("user", "company", "role", "is_active", "invited_by", "joined_at")
    list_filter = ("role", "is_active")
    search_fields = ("user__email", "company__name", "company__slug")
    readonly_fields = ("created_at", "updated_at", "joined_at")
    autocomplete_fields = ("user", "company", "invited_by")
