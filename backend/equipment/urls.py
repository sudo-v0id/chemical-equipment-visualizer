from django.urls import path
from .views import getDataview

urlpatterns = [
    path('data/', getDataview.as_view(), name='get-data'),
]