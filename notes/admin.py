# notes/admin.py
from django.contrib import admin
from .models import Note
from .models import Author


# Register your models here.

# Note Model Admin
admin.site.register(Note)

# Author Model Admin
admin.site.register(Author)
