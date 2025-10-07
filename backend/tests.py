"""
Comprehensive Test Suite for TODO-APP Backend
Tests written specifically for your application structure
"""

from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from datetime import timedelta
import time

# ✅ FIXED IMPORTS: use absolute imports instead of relative ones
from tasks.models import Task
from tasks.serializers import TaskSerializer


# ============================================================================ #
# MODEL UNIT TESTS
# ============================================================================ #

class TaskModelTests(TestCase):
    """Unit tests for Task model"""

    def test_task_creation(self):
        """Test creating a task with all fields"""
        task = Task.objects.create(
            title='Buy groceries',
            description='Milk, eggs, bread',
            is_completed=False
        )
        self.assertEqual(task.title, 'Buy groceries')
        self.assertEqual(task.description, 'Milk, eggs, bread')
        self.assertFalse(task.is_completed)
        self.assertIsNotNone(task.created_at)
        self.assertIsNotNone(task.updated_at)

    def test_task_str_method(self):
        """Test task string representation returns title"""
        task = Task.objects.create(
            title='Test Task',
            description='Test Description'
        )
        self.assertEqual(str(task), 'Test Task')

    def test_task_default_values(self):
        """Test task default field values"""
        task = Task.objects.create(
            title='Default Test',
            description='Testing defaults'
        )
        self.assertFalse(task.is_completed)
        self.assertIsNotNone(task.created_at)
        time_diff = timezone.now() - task.created_at
        self.assertLess(time_diff.total_seconds(), 60)

    def test_task_completion_toggle(self):
        """Test marking task as completed"""
        task = Task.objects.create(
            title='Complete Me',
            description='Test completion',
            is_completed=False
        )
        task.is_completed = True
        task.save()
        updated_task = Task.objects.get(pk=task.pk)
        self.assertTrue(updated_task.is_completed)

    def test_task_updated_at_changes(self):
        """Test that updated_at changes when task is modified"""
        task = Task.objects.create(
            title='Update Test',
            description='Original description'
        )
        original_updated_at = task.updated_at
        time.sleep(0.001)
        task.description = 'Modified description'
        task.save()
        self.assertNotEqual(task.updated_at, original_updated_at)

    def test_task_ordering(self):
        """Test tasks are ordered by created_at descending (newest first)"""
        task1 = Task.objects.create(title='First Task', description='Created first')
        time.sleep(0.001)
        task2 = Task.objects.create(title='Second Task', description='Created second')
        time.sleep(0.001)
        task3 = Task.objects.create(title='Third Task', description='Created third')
        tasks = Task.objects.all()
        self.assertEqual(tasks[0].id, task3.id)
        self.assertEqual(tasks[1].id, task2.id)
        self.assertEqual(tasks[2].id, task1.id)

    def test_task_title_max_length(self):
        """Test task title respects max_length=255"""
        long_title = 'A' * 255
        task = Task.objects.create(title=long_title, description='Test')
        self.assertEqual(len(task.title), 255)

    def test_task_db_table_name(self):
        """Test that model uses correct database table name"""
        self.assertEqual(Task._meta.db_table, 'tasks')


# ============================================================================ #
# SERIALIZER UNIT TESTS
# ============================================================================ #

class TaskSerializerTests(TestCase):
    """Unit tests for TaskSerializer"""

    def test_serializer_with_valid_data(self):
        data = {'title': 'Valid Task', 'description': 'Valid Description', 'is_completed': False}
        serializer = TaskSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data['title'], 'Valid Task')

    def test_serializer_missing_title(self):
        data = {'description': 'Missing title'}
        serializer = TaskSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('title', serializer.errors)

    def test_serializer_missing_description(self):
        data = {'title': 'Missing description'}
        serializer = TaskSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('description', serializer.errors)

    def test_serializer_empty_title(self):
        data = {'title': '', 'description': 'Empty title'}
        serializer = TaskSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('title', serializer.errors)

    def test_serializer_read_only_fields(self):
        task = Task.objects.create(title='Test Task', description='Test Description')
        serializer = TaskSerializer(task)
        self.assertIn('created_at', serializer.data)
        self.assertIn('updated_at', serializer.data)
        self.assertIn('id', serializer.data)

    def test_serializer_cannot_modify_readonly_fields(self):
        task = Task.objects.create(title='Original', description='Original')
        fake_time = timezone.now() - timedelta(days=365)
        data = {'title': 'Updated', 'description': 'Updated', 'created_at': fake_time, 'updated_at': fake_time}
        serializer = TaskSerializer(task, data=data)
        self.assertTrue(serializer.is_valid())
        updated_task = serializer.save()
        self.assertNotEqual(updated_task.created_at, fake_time)

    def test_serializer_all_fields_present(self):
        task = Task.objects.create(title='Test', description='Test')
        serializer = TaskSerializer(task)
        expected_fields = ['id', 'title', 'description', 'is_completed', 'created_at', 'updated_at']
        for field in expected_fields:
            self.assertIn(field, serializer.data)


# ============================================================================ #
# API INTEGRATION TESTS - TaskListCreateView
# ============================================================================ #

class TaskListCreateViewTests(APITestCase):
    """Integration tests for GET /tasks/ and POST /tasks/"""

    def setUp(self):
        self.client = APIClient()
        self.url = reverse('task-list-create')

    def test_get_empty_task_list(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 0)

    def test_get_incomplete_tasks_only(self):
        Task.objects.create(title='Incomplete 1', description='Not done', is_completed=False)
        Task.objects.create(title='Incomplete 2', description='Not done', is_completed=False)
        Task.objects.create(title='Completed Task', description='Done', is_completed=True)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
        for task in response.data:
            self.assertFalse(task['is_completed'])

    def test_get_maximum_5_tasks(self):
        for i in range(10):
            Task.objects.create(title=f'Task {i}', description=f'Description {i}', is_completed=False)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 5)

    def test_get_tasks_ordered_by_newest_first(self):
        t1 = Task.objects.create(title='First', description='First')
        time.sleep(0.001)
        t2 = Task.objects.create(title='Second', description='Second')
        time.sleep(0.001)
        t3 = Task.objects.create(title='Third', description='Third')
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        ids = [t['id'] for t in response.data]
        self.assertTrue(ids[0] > ids[1] > ids[2])

    def test_create_task_success(self):
        data = {'title': 'New Task', 'description': 'New Description'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 1)

    def test_create_task_without_title(self):
        data = {'description': 'No title'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('title', response.data)

    def test_create_task_without_description(self):
        data = {'title': 'No description'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('description', response.data)

    def test_create_task_with_empty_fields(self):
        data = {'title': '', 'description': ''}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_create_multiple_tasks(self):
        for i in range(3):
            data = {'title': f'Task {i}', 'description': f'Description {i}'}
            response = self.client.post(self.url, data, format='json')
            self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 3)


# ============================================================================ #
# API INTEGRATION TESTS - TaskCompleteView
# ============================================================================ #

class TaskCompleteViewTests(APITestCase):
    """Integration tests for PATCH /tasks/<id>/complete/"""

    def setUp(self):
        self.client = APIClient()
        self.task = Task.objects.create(title='Test Task', description='Test Description')
        self.url = reverse('task-complete', kwargs={'pk': self.task.pk})

    def test_complete_task_success(self):
        response = self.client.patch(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.task.refresh_from_db()
        self.assertTrue(self.task.is_completed)

    def test_complete_nonexistent_task(self):
        response = self.client.patch('/api/tasks/99999/complete/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_complete_task_wrong_method_get(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)

    def test_complete_task_with_invalid_id_format(self):
        response = self.client.patch('/api/tasks/invalid/complete/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)


# ============================================================================ #
# END-TO-END INTEGRATION TESTS
# ============================================================================ #

class EndToEndTests(APITestCase):
    """End-to-end workflow tests"""

    def setUp(self):
        self.client = APIClient()
        self.list_url = reverse('task-list-create')

    def test_complete_workflow_create_and_complete(self):
        create_data = {'title': 'Buy groceries', 'description': 'Milk, bread, eggs'}
        create_response = self.client.post(self.list_url, create_data, format='json')
        task_id = create_response.data['id']
        complete_url = reverse('task-complete', kwargs={'pk': task_id})
        complete_response = self.client.patch(complete_url)
        self.assertEqual(complete_response.status_code, status.HTTP_200_OK)
        list_response = self.client.get(self.list_url)
        self.assertEqual(len(list_response.data), 0)

    def test_create_multiple_complete_some(self):
        task_ids = []
        for i in range(7):
            data = {'title': f'Task {i}', 'description': f'Description {i}'}
            response = self.client.post(self.list_url, data, format='json')
            task_ids.append(response.data['id'])
        for i in [0, 2, 4]:
            url = reverse('task-complete', kwargs={'pk': task_ids[i]})
            self.client.patch(url)
        response = self.client.get(self.list_url)
        self.assertLessEqual(len(response.data), 5)
        for task in response.data:
            self.assertFalse(task['is_completed'])


# ============================================================================ #
# EDGE CASES AND ERROR HANDLING TESTS
# ============================================================================ #

class EdgeCaseTests(APITestCase):
    """Tests for edge cases and unusual scenarios"""

    def setUp(self):
        self.client = APIClient()
        self.list_url = reverse('task-list-create')

    def test_complete_task_with_negative_id(self):
        response = self.client.patch('/api/tasks/-1/complete/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_complete_task_with_zero_id(self):
        response = self.client.patch('/api/tasks/0/complete/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
