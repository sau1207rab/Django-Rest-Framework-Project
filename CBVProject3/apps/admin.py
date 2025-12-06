from django.contrib import admin
from apps.models import Company

class CompanyAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'ceo']

admin.site.register(Company, CompanyAdmin)