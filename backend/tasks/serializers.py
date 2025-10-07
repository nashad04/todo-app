from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    # This converts Task objects to JSON and validatets input
    
    class Meta:
        model=Task
        fields = ['id', 'title', 'description', 'is_completed', 'created_at', 'updated_at'] # this is one method or we can __all__
        read_only_fields = ['created_at', 'updated_at'] # Can't change these