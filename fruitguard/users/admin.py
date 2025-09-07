from django.contrib import admin
from .models import Users

@admin.register(Users)
class UsersAdmin(admin.ModelAdmin):
    list_display = ['user_id', 'first_name', 'last_name', 'email', 'user_type', 'created_at']
    search_fields = ['first_name', 'last_name', 'email', 'user_type']
