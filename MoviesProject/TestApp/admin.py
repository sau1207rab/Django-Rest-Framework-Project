from django.contrib import admin
from TestApp.models import Movies
# Register your models here.
class MovieAdmin(admin.ModelAdmin):
    list_display = ['rdate','moviename','hero','heroine','rating']
admin.site.register(Movies,MovieAdmin)