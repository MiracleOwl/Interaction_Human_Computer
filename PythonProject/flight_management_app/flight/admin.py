from django.contrib import admin
from .models import Cuisine, Restaurant, Reservation


@admin.register(Cuisine)
class CuisineAdmin(admin.ModelAdmin):
    list_display = ("name", "country_of_origin", "trending")


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ("name", "address", "cuisine", "max_capacity")


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("restaurant", "date_time", "number_of_guests", "status", "user")
    list_filter = ("status",)

    exclude = ("user",)

    def save_model(self, request, obj, form, change):
        if not obj.pk:
            obj.user = request.user
        super().save_model(request, obj, form, change)