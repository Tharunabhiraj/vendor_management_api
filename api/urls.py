from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import VendorViewSet, ServiceViewSet, AvailabilityViewSet, BookingViewSet, ReviewViewSet

router = DefaultRouter()
router.register(r'vendors', VendorViewSet)
router.register(r'services', ServiceViewSet)
router.register(r'availability', AvailabilityViewSet)
router.register(r'bookings', BookingViewSet)
router.register(r'reviews', ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),
]