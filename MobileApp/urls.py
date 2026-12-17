from django.urls import path
from .views import (
    MobileAppListCreateAPIView,
    MobileAppDetailAPIView
)

urlpatterns = [

    path(
        '',
        MobileAppListCreateAPIView.as_view(),
        name='MobileApp-list-create'
    ),

    path(
        '<int:pk>/',
        MobileAppDetailAPIView.as_view(),
        name='MobileApp-detail'
    ),
]
