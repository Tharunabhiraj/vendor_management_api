from django.contrib import admin
from .models import Vendor, Service, Booking, Review, Availability

@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "user", "rating", "total_bookings")
    search_fields = ("name", "user__username")
    list_filter = ("rating",)

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "vendor", "base_price", "dynamic_pricing")
    search_fields = ("name", "vendor__name")

@admin.register(Availability)
class AvailabilityAdmin(admin.ModelAdmin):
    list_display = ("id", "vendor", "date", "is_available")
    list_filter = ("date", "is_available")

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id", "vendor", "service", "user", "date", "total_cost", "status")
    search_fields = ("vendor__name", "service__name", "user__username")
    list_filter = ("status", "date")

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("id", "vendor", "user", "rating", "created_at")
    list_filter = ("rating", "created_at")
    search_fields = ("vendor__name", "user__username")

