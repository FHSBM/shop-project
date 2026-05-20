from django.contrib import admin
from .models import Customer


class CustomerAdmin(admin.ModelAdmin):

    list_display = ['name', 'phone', 'email']

    readonly_fields = ['email']


admin.site.register(Customer, CustomerAdmin)