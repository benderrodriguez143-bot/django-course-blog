from django.contrib import admin
from .models import Person, Tasks, Article

admin.site.register(Person)
admin.site.register(Tasks)
admin.site.register(Article)