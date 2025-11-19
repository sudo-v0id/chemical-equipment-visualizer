from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import EquipmentData
from .serializers import EquipmentSerializer

class getDataview(APIView):
    def get(self,request):
        equipment = EquipmentData.objects.all()
        serializer = EquipmentSerializer(equipment,many = True)
        return Response(serializer.data)