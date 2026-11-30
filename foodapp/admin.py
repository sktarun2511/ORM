from django.contrib import admin

from .models import FoodOrder


@admin.register(FoodOrder)
class FoodOrderAdmin(admin.ModelAdmin):
    list_display = (
        "customer_name",
        "food_name",
        "quantity",
        "price",
        "order_date",
        "total_price",
    )
    readonly_fields = ("order_date",)

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


admin.site.site_header = "Food Order Management System"
admin.site.site_title = "Food Order Management System"
admin.site.index_title = "Food Order Management"
