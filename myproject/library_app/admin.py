from django.contrib import admin

from library_app.models import*
admin.site.register([authorModel,categoryModel,bookModel])

