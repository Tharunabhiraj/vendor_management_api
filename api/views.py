from django.shortcuts import render
from rest_framework import viewsets
from .models import Vendor, Service, Booking, Review, Availability
from .serializers import VendorSerializer, ServiceSerializer, BookingSerializer, ReviewSerializer, AvailabilitySerializer
from rest_framework.permissions import IsAuthenticated
class VendorViewSet(viewsets.ModelViewSet):
    queryset = Vendor.objects.all()
    serializer_class = VendorSerializer
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer

class AvailabilityViewSet(viewsets.ModelViewSet):
    queryset = Availability.objects.all()
    serializer_class = AvailabilitySerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]
    def perform_create(self, serializer):
        # auto-assign user
        service = serializer.validated_data["service"]
        vendor = service.vendor
        base_price = service.base_price
        tax = base_price * 0.1   # 10% tax
        commission = base_price * 0.15  # 15% platform fee
        total = base_price + tax + commission

        serializer.save(user=self.request.user, total_cost=total, status="confirmed")

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer



