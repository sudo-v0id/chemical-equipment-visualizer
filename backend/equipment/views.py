from django.shortcuts import render
from django.contrib.auth import authenticate
from django.http import HttpResponse
from rest_framework.parsers import MultiPartParser
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
import pandas as pd
from rest_framework.views import APIView
from rest_framework.response import Response
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from datetime import datetime
import io
from .models import EquipmentData
from .models import UploadHistory
from .serializers import EquipmentSerializer,UploadHistorySerializer

class LoginView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        
        user = authenticate(username=username, password=password)
        
        if user:
            token, created = Token.objects.get_or_create(user=user)
            return Response({
                'token': token.key,
                'username': user.username
            })
        else:
            return Response(
                {'error': 'Invalid credentials'},
                status=status.HTTP_401_UNAUTHORIZED
            )

class getDataview(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        equipment = EquipmentData.objects.all()
        serializer = EquipmentSerializer(equipment,many = True)
        return Response(serializer.data)

class GetHistory(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        history = UploadHistory.objects.order_by('-upload_date')[:5]
        serializer = UploadHistorySerializer(history,many = True)
        return Response(serializer.data)
    
class UploadCsv(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser]
    
    def post(self, request):
        file = request.FILES.get('file')
        if not file:
            return Response(
                {'error': "No file provided"},
                status = status.HTTP_400_BAD_REQUEST
            )
        
        df = pd.read_csv(file)

        EquipmentData.objects.all().delete()

        for _, row in df.iterrows():
            EquipmentData.objects.create(
                equipment_name =row['Equipment Name'],
                equipment_type = row['Type'],
                flowrate = row['Flowrate'],
                pressure = row['Pressure'],
                temperature = row['Temperature']
            )
        
        stats = {
            'total_count': len(df),
            'avg_flowrate': df['Flowrate'].mean(),
            'avg_pressure': df['Pressure'].mean(),
            'avg_temperature': df['Temperature'].mean(),
            'type_distribution': df['Type'].value_counts().to_dict()
        }
        
        UploadHistory.objects.create(**stats)
        
        if UploadHistory.objects.count() > 5:
            oldest = UploadHistory.objects.order_by('upload_date').first()
            oldest.delete()

        return Response({'message': 'success', 'stats': stats})

class GenerateReportView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        equipment = EquipmentData.objects.all()
        
        if not equipment.exists():
            return Response(
                {'error': 'No data available to generate report'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Calculate statistics
        total_count = equipment.count()
        avg_flowrate = sum(e.flowrate for e in equipment) / total_count
        avg_pressure = sum(e.pressure for e in equipment) / total_count
        avg_temperature = sum(e.temperature for e in equipment) / total_count
        
        # Calculate type distribution
        type_dist = {}
        for e in equipment:
            type_dist[e.equipment_type] = type_dist.get(e.equipment_type, 0) + 1
        
        # Create PDF
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        elements = []
        styles = getSampleStyleSheet()
        
        # Title
        title = Paragraph("Equipment Report", styles['Title'])
        elements.append(title)
        elements.append(Spacer(1, 12))
        
        # Generated date
        date_text = Paragraph(f"<b>Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles['Normal'])
        elements.append(date_text)
        elements.append(Spacer(1, 12))
        
        # Summary statistics
        summary_title = Paragraph("<b>Summary Statistics</b>", styles['Heading2'])
        elements.append(summary_title)
        elements.append(Spacer(1, 6))
        
        summary_data = [
            ['Total Equipment Count:', str(total_count)],
            ['Average Flowrate:', f'{avg_flowrate:.2f}'],
            ['Average Pressure:', f'{avg_pressure:.2f}'],
            ['Average Temperature:', f'{avg_temperature:.2f}']
        ]
        summary_table = Table(summary_data, colWidths=[200, 100])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(summary_table)
        elements.append(Spacer(1, 20))
        
        # Type distribution
        type_title = Paragraph("<b>Equipment Type Distribution</b>", styles['Heading2'])
        elements.append(type_title)
        elements.append(Spacer(1, 6))
        
        type_data = [['Equipment Type', 'Count']]
        for eq_type, count in type_dist.items():
            type_data.append([eq_type, str(count)])
        
        type_table = Table(type_data)
        type_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(type_table)
        elements.append(Spacer(1, 20))
        
        # Equipment data
        data_title = Paragraph("<b>Equipment Data</b>", styles['Heading2'])
        elements.append(data_title)
        elements.append(Spacer(1, 6))
        
        equipment_data = [['Name', 'Type', 'Flowrate', 'Pressure', 'Temp']]
        for e in equipment:
            equipment_data.append([
                e.equipment_name,
                e.equipment_type,
                str(e.flowrate),
                str(e.pressure),
                str(e.temperature)
            ])
        
        equipment_table = Table(equipment_data, colWidths=[120, 80, 70, 70, 70])
        equipment_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(equipment_table)
        
        # Build PDF
        doc.build(elements)
        
        pdf = buffer.getvalue()
        buffer.close()
        
        response = HttpResponse(pdf, content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="equipment_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf"'
        
        return response