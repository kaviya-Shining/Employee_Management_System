from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'employee_id',
        'name',
        'email',
        'department',
        'designation',
        'salary',
    )

    search_fields = (
        'employee_id',
        'name',
        'email',
    )

    list_filter = (
        'department',
    )

