from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Challenge, AcceptedChallenge

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Role Info', {'fields': ('is_admin',)}),
    )
    list_display = ('username', 'email', 'is_active', 'is_staff', 'is_superuser', 'is_admin')

@admin.register(Challenge)
class ChallengeAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_by', 'created_at', 'time_limit')
    search_fields = ('title', 'description', 'created_by__username')
    list_filter = ('created_at',)

@admin.register(AcceptedChallenge)
class AcceptedChallengeAdmin(admin.ModelAdmin):
    list_display = ('challenge', 'user', 'accepted_at', 'deadline')
    search_fields = ('challenge__title', 'user__username')
    list_filter = ('accepted_at',)

