from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Task
from .serializers import TaskSerializer


class TaskListCreateView(generics.ListCreateAPIView):
    """
    GET: Returns List of task (only 5 most recent, not completedd)
    POST: create a new task
    """
    serializer_class = TaskSerializer
    
    def get_queryset(self):
        # get only incomplete tasks, maximum 5, newest first
        return Task.objects.filter(is_completed=False).order_by('-created_at')[:5]
    
    
class TaskCompleteView(APIView):
    """
    PATCH: Marks a task as completed
    """
    def patch(self, request, pk):
        try:
            # Find th task by id
            task = Task.objects.get(pk=pk)
            # Mark it as completed
            task.is_completed = True
            task.save()
            return Response({'message': 'Task completed!'}, status=200)
        except Task.DoesNotExist:
            return Response({'error' : 'Task not found'}, status=404)


# Create your views here.
