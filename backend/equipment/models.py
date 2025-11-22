from django.db import models

class EquipmentData(models.Model):
    equipment_name = models.CharField(max_length=200)
    equipment_type = models.CharField(max_length=200)
    flowrate = models.FloatField()
    pressure = models.FloatField()
    temperature = models.FloatField()
    uploaded_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['-uploaded_at']
    def __str__(self):
        return f"{self.equipment_name} - {self.equipment_type}"
    
class UploadHistory(models.Model):
    upload_date = models.DateTimeField(auto_now_add=True)
    total_count = models.IntegerField()
    avg_flowrate = models.FloatField()
    avg_pressure = models.FloatField()
    avg_temperature = models.FloatField()
    type_distribution = models.JSONField()

    class Meta:
        ordering = ['-upload_date']
    def __str__(self):
        return f"{self.upload_date} - {self.total_count}"
    
