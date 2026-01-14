from django.contrib import admin
from .models import Product, Popular, Client, Category

class PopularInline(admin.TabularInline):
    model = Popular
    extra = 0
    autocomplete_fields = ["name"]

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ( "name", "is_active")
    search_fields = ('name',)
    ordering = ("id",)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "ctg", 'is_there', 'is_Product', 'image')
    search_fields = ('name', 'description')
    ordering = ("id",)

    fieldsets = (
            ("muhim informatsoya", {
                "fields": ("name", "ctg", 'is_Product')
            }),
            ("yozilish", {
                "fields": ("description",)
            }),
            ("rasm", {
                "fields": ("image",)
            }),
        )
@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("name", 'product')




