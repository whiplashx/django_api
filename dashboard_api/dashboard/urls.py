from django.urls import path
from . import views

urlpatterns = [
    path('', views.btc_php, name='home'),
]
