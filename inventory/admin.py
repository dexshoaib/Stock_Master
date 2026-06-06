from django.contrib import admin
from . models import Inventory

# Register your models here.
class Inventoryadmin(admin.ModelAdmin):
    list_display=('product_name','quantity','price','product_category','created_at','modified_at')
    search_fields=('product_name',)
admin.site.register(Inventory,Inventoryadmin)
