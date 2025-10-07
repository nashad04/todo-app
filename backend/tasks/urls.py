from django.urls import path
from .views import TaskListCreateView, TaskCompleteView


urlpatterns = [
    path('tasks/', TaskListCreateView.as_view(), name='task-list-create'),
    # GET http://localhost:8000/api/tasks/= Get All tasks
    #POST http://localhost:8000/api/tasks/= crete new task
    
    path('tasks/<int:pk>/complete/', TaskCompleteView.as_view(), name='task-complete'),
    # PATCH http://localhost:800/api/tasks/1/complete/ = Mark task 1 as done
]
