from django.contrib import admin
from .models import Product, Popular, Client, Category

class PopularInline(admin.TabularInline):
    model = Popular
    extra = 0
    autocomplete_fields = ["name"]

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "is_active")
    search_fields = ('name',)
    ordering = ("id",)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "ctg", '')
    search_fields = ('name',)
    ordering = ("id",)

# class OrderInline(admin.TabularInline):
#     model = Order
#     extra = 0
#     autocomplete_fields = ["product"]
#
#
# # =========================
# # CATEGORY ADMIN
# # =========================
# @admin.register(Category)
# class CategoryAdmin(admin.ModelAdmin):
#     list_display = ("id", "title")
#     search_fields = ("title",)
#     ordering = ("id",)
#
# @admin.register(Balance)
# class CategoryAdmin(admin.ModelAdmin):
#     list_display = ("id", "balance")
#     search_fields = ("balance",)
#     ordering = ("id",)
#
#
# # =========================
# # PRODUCT ADMIN
# # =========================
# @admin.register(Product)
# class ProductAdmin(admin.ModelAdmin):
#     list_display = (
#         "id",
#         "name",
#         "ctg",
#         "price",
#     )
#
#     list_filter = ("ctg",)
#     search_fields = ("name", "description")
#     ordering = ("id",)
#
#     autocomplete_fields = ("ctg",)
#
#     fieldsets = (
#         ("Основная информация", {
#             "fields": ("name", "ctg", "price")
#         }),
#         ("Описание", {
#             "fields": ("description",)
#         }),
#         ("Изображение", {
#             "fields": ("image",)
#         }),
#     )
#
#     inlines = [OrderInline]
#
#
# # =========================
# # ORDER ADMIN
# # =========================
# @admin.register(Order)
# class OrderAdmin(admin.ModelAdmin):
#     list_display = (
#         "id",
#         "order",
#         "product",
#     )
#
#     list_filter = ("product",)
#     ordering = ("id",)

