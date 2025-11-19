from rest_framework import serializers
from .models import EquipmentData,UploadHistory
class EquipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = EquipmentData
        fields = '__all__'


class UploadHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = UploadHistory
        fields = '__all__'

