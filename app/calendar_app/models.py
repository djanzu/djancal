from django.db import models
from django.utils import timezone

# Create your models here.

class Content(models.Model):
    PROPERTY_CHOICES = [
        ('info', '情報'),
        ('todo', 'すべきこと'),
    ]
    
    datetime = models.DateTimeField(default=timezone.now)
    naiyou = models.CharField(max_length=300)
    property = models.CharField(max_length=10, choices=PROPERTY_CHOICES, default='info')
    
    class Meta:
        db_table = 'contents'
        ordering = ['datetime']
    
    def __str__(self):
        return f"{self.datetime.strftime('%Y-%m-%d %H:%M')} - {self.naiyou}"
