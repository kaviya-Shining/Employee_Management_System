from django.contrib import admin
from.models import MobileApp

@admin.register(MobileApp)
class EmployeeAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'customer_id',
        'name',
        'email',
        'category',
        'designation',
        'price',
    )

    search_fields = (
        'customer_id',
        'name',
        'email',
    )

    list_filter = (
        'category',
    )
