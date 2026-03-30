from django.contrib import admin
from .models import Contact, About, Author, Tag, Blog, Comment


admin.site.register(Contact)
admin.site.register(About)
admin.site.register(Author)
admin.site.register(Tag)
admin.site.register(Blog)
admin.site.register(Comment)