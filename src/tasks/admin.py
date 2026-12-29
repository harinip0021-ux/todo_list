from django.contrib import admin
from .models import Task,Category
# Register your models here.
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'priority', 'status')
    list_filter = ('category', 'priority', 'status')
    search_fields = ('title',)
admin.site.register(Category)