from django.contrib import admin
from .models import Category, Product, Order, Cart, ProductImage


class ProductImageAdmin(admin.StackedInline):
    model = ProductImage

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "parent", )


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'description', 'created_at', 'price')
    inlines = (ProductImageAdmin, )

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', )


admin.site.register(Cart)