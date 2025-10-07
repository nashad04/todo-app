from django.test import TestCase
from django.utils import timezone
from .models import Task


class TaskModelTest(TestCase):
    def setUp(self):
        # Create a few tasks to test
        self.task1 = Task.objects.create(
            title="Task 1",
            description="First task",
            created_at=timezone.now()
        )
        self.task2 = Task.objects.create(
            title="Task 2",
            description="Second task",
            created_at=timezone.now() + timezone.timedelta(seconds=10)
        )

    def test_task_creation(self):
        """Test that tasks are created correctly"""
        task = Task.objects.create(title="New Task", description="Testing create")
        self.assertEqual(task.title, "New Task")
        self.assertFalse(task.is_completed)
        self.assertIsNotNone(task.created_at)
        self.assertIsNotNone(task.updated_at)

    def test_str_method(self):
        """Test that the __str__ method returns the title"""
        self.assertEqual(str(self.task1), "Task 1")

    def test_default_is_completed_value(self):
        """Test that is_completed defaults to False"""
        task = Task.objects.create(title="Check Default", description="Testing default")
        self.assertFalse(task.is_completed)

    def test_ordering_by_created_at(self):
        """Test that tasks are ordered by newest first"""
        tasks = Task.objects.all()
        # Because ordering = ['-created_at'], task2 (newer) should come first
        self.assertEqual(tasks[0], self.task2)
        self.assertEqual(tasks[1], self.task1)