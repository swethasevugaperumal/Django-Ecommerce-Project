from django.contrib import admin

# Register your models here.
from .models import CategoryModel,ProductsModel

admin.site.register(CategoryModel)
admin.site.register(ProductsModel)
