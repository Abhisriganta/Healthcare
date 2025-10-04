from django.contrib import admin

# Register your models here.
from .models import Patient, Doctor, Mapping

admin.site.register(Patient)
admin.site.register(Doctor)
admin.site.register(Mapping)
