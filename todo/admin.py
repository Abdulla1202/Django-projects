from django.contrib import admin
from todo.models import TODOO


@admin.register(TODOO)
class TODOOAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'status', 'date')
    list_filter = ('status', 'date')
    search_fields = ('title', 'user__username')
    list_per_page = 25
