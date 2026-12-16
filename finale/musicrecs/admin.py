from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import song_input, mood

admin.site.register(song_input)
admin.site.register(mood)
