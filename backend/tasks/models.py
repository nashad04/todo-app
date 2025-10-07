from django.db import models
from django.utils import timezone


class Task(models.Model):
    
    # This Creates a Table with thsese Columns:
    title = models.CharField(max_length=255) #Task Title (text, max 255 chars)
    description = models.TextField() # Task Descripton (Long Text)
    is_completed = models.BooleanField(default=False) # Is Task Done Or Not True/False
    created_at = models.DateTimeField(default=timezone.now) # when created
    updated_at = models.DateTimeField(auto_now=True) # When Last Updated
    
    class Meta:
        db_table = 'tasks' # Name Of Table in Database
        ordering = ['-created_at'] # Show newest first
        
        
    def __str__(self):
        return self.title #what to show when printing this object

# Create your models here.
