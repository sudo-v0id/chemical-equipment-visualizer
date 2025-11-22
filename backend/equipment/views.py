from django.shortcuts import render
from rest_framework.parsers import MultiPartParser
from rest_framework import status
import pandas as pd
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import EquipmentData
from .models import UploadHistory
from .serializers import EquipmentSerializer,UploadHistorySerializer

class getDataview(APIView):
    def get(self,request):
        equipment = EquipmentData.objects.all()
        serializer = EquipmentSerializer(equipment,many = True)
        return Response(serializer.data)

class GetHistory(APIView):
    def get(self,request):
        history = UploadHistory.objects.order_by('-upload_date')[:5]
        serializer = UploadHistorySerializer(history,many = True)
        return Response(serializer.data)
    
class UploadCsv(APIView):
    parser_classes = [MultiPartParser]
    def post(self,request):
        file = request.FILES.get('file')
        if not file:
            return Response(
                {'error': "No file provided"},
                status = status.HTTP_400_BAD_REQUEST
            )
        df = pd.read_csv(file)


        EquipmentData.objects.all().delete()

        for _,row in df.iterrows():
            EquipmentData.objects.create(
                equipment_name =row['Equipment Name'],
                equipment_type = row['Type'],
                flowrate = row['Flowrate'],
                pressure = row['Pressure'],
                temperature = row['Temperature']
            )
        stats = {
            'total_count': len(df),
            'avg_flowrate':df['Flowrate'].mean(),
            'avg_pressure':df['Pressure'].mean(),
            'avg_temperature':df['Temperature'].mean(),
            'type_distribution': df['Type'].value_counts().to_dict()
            
        }       
        UploadHistory.objects.create(**stats)
        if UploadHistory.objects.count() > 5:
            oldest = UploadHistory.objects.order_by('upload_date').first()
            oldest.delete()

        return Response({'message':'success','stats': stats})


        