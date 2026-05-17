from django.urls import path
from .views import DeviceView, LogView

urlpatterns = [
    path('devices', DeviceView.as_view()),
    path('logs', LogView.as_view()),
]