from django.contrib import admin
from .models import Department, Professor, Programs

admin.site.register(Department)
admin.site.register(Professor)
admin.site.register(Programs)