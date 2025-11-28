from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ("username", "fullname", 'email', 'phone', 'status', 'is_staff', 'is_active')
    list_filter = ('status', 'is_staff', 'is_active')

    fieldsets = (
    (None, {"fields": ("username", "password")}),
    ("Personal info", {"fields": ('fullname', 'email', 'phone', 'address', 'image')}),
    ("Permissions", {"fields": ("status", 'is_staff', 'is_superuser', 'is_active', 'groups', 'user_permissions')}),
    ("Impoetant dates", {"fields": ("last_login", "date_joined")})
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                'username', 'email', 'phone', 'fullname', 'address',
                "status",
                "password1", "password2",
                "is_staff", "is_superuser", "is_active"
            ),
        }),
    )

    search_fields = ('username', 'fullname', 'email', 'phone')
    ordering = ("id",)