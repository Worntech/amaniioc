from django.contrib import admin
from .models import *
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin


class MyUserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'date_joined', 'last_login', 'is_admin', 'is_active')
    search_fields = ('email', 'first_name', 'last_name')
    readonly_fields = ('date_joined', 'last_login')
    filter_horizontal = ()
    list_filter = ('last_login',)
    fieldsets = ()

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'username', 'password1', 'password2'),
        }),
    )

    ordering = ('email',)


@admin.register(BackupRecord)
class BackupRecordAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "backup_type",
        "status",
        "file_size",
        "created_by",
        "created_at",
        "restored_at",
    )
    list_filter = ("backup_type", "status", "created_at", "restored_at")
    search_fields = ("title", "notes", "file")
    readonly_fields = (
        "file_size",
        "metadata",
        "last_error",
        "created_at",
        "updated_at",
        "restored_at",
    )

@admin.register(SmsMessageLog)
class SmsMessageLogAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "phone_number",
        "source",
        "recipient_type",
        "status",
        "created_at",
    )
    list_filter = ("source", "recipient_type", "status", "created_at")
    search_fields = ("phone_number", "message", "provider_message_id", "error_message")
    readonly_fields = ("created_at",)

admin.site.register(MyUser, MyUserAdmin)
admin.site.register(Contact)

# from django.contrib import admin
# from .  models import *

# from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
# from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

# class MyUserAdmin(BaseUserAdmin):
#     list_display=('username', 'email', 'date_joined', 'last_login', 'is_admin', 'is_active')
#     search_fields=('email', 'first_name', 'last_name')
#     readonly_fields=('date_joined', 'last_login')
#     filter_horizontal=()
#     list_filter=('last_login',)
#     fieldsets=()

#     add_fieldsets=(
#         (None,{
#             'classes':('wide'),
#             'fields':('email', 'username', 'password1', 'password2'),
#         }),
#     )

#     ordering=('email',)

# # Register your models here.
# admin.site.register(MyUser, MyUserAdmin)
# admin.site.register(Contact)

