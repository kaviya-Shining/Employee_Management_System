from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import MobileApp
from .serializers import MobileAppSerializer

class MobileAppListCreateAPIView(generics.ListCreateAPIView):
    queryset = MobileApp.objects.all()
    serializer_class = MobileAppSerializer
    permission_classes = [IsAuthenticated]

class MobileAppDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MobileApp.objects.all()
    serializer_class = MobileAppSerializer
    permission_classes = [IsAuthenticated]
pass

