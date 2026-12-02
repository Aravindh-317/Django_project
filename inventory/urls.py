from django.urls import path
from .views import *

urlpatterns = [
    path('home/', home, name='home'),
    path('add_product/', add_product, name='add_product'),
    path('view_product/', view_product, name='view_product'),
]
