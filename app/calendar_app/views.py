from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from datetime import datetime, timedelta
from calendar import monthrange
from .models import Content
from .serializers import ContentSerializer

# Create your views here.

class ContentViewSet(viewsets.ModelViewSet):
    queryset = Content.objects.all()
    serializer_class = ContentSerializer
    
    @action(detail=False, methods=['get'])
    def monthly(self, request):
        """指定された月のコンテンツを取得"""
        year = int(request.GET.get('year', timezone.now().year))
        month = int(request.GET.get('month', timezone.now().month))
        
        # 月の開始日と終了日を計算
        start_date = datetime(year, month, 1)
        if month == 12:
            end_date = datetime(year + 1, 1, 1) - timedelta(days=1)
        else:
            end_date = datetime(year, month + 1, 1) - timedelta(days=1)
        
        # その月のコンテンツを取得
        contents = Content.objects.filter(
            datetime__year=year,
            datetime__month=month
        ).order_by('datetime')
        
        # 日付ごとにグループ化
        calendar_data = {}
        for content in contents:
            date_key = content.datetime.strftime('%Y-%m-%d')
            if date_key not in calendar_data:
                calendar_data[date_key] = []
            calendar_data[date_key].append({
                'id': content.id,
                'datetime': content.datetime,
                'naiyou': content.naiyou,
                'property': content.property
            })
        
        return Response({
            'year': year,
            'month': month,
            'calendar_data': calendar_data
        })
    
    @action(detail=False, methods=['post'])
    def create_for_date(self, request):
        """指定された日付のコンテンツを作成"""
        date_str = request.data.get('date')
        naiyou = request.data.get('naiyou')
        property_type = request.data.get('property', 'info')
        
        if not date_str or not naiyou:
            return Response(
                {'error': '日付と内容は必須です'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # 日付文字列をdatetimeに変換
            date_obj = datetime.strptime(date_str, '%Y-%m-%d')
            datetime_obj = datetime.combine(date_obj, datetime.min.time())
            
            content = Content.objects.create(
                datetime=datetime_obj,
                naiyou=naiyou,
                property=property_type
            )
            
            serializer = self.get_serializer(content)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
            
        except ValueError:
            return Response(
                {'error': '無効な日付形式です'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
