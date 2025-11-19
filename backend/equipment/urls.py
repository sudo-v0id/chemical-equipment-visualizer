from django.urls import path
from .views import getDataview,UploadCsv,GetHistory

urlpatterns = [
    path('data/', getDataview.as_view(), name='get-data'),
    path('upload/',UploadCsv.as_view(), name="upload csv"),
    path('history/', GetHistory.as_view(),name = 'history' )
]