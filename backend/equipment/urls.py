from django.urls import path
from .views import getDataview,UploadCsv,GetHistory,LoginView,GenerateReportView

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('data/', getDataview.as_view(), name='get-data'),
    path('upload/',UploadCsv.as_view(), name="upload csv"),
    path('history/', GetHistory.as_view(),name = 'history' ),
    path('generate-report/', GenerateReportView.as_view(), name='generate-report'),
]