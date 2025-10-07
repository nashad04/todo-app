from django.urls import reverse
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from tasks.models import Task

class TaskIntegrationTests(APITestCase):
    """Integration tests for Task API"""

    def setUp(self):
        self.client = APIClient()
        self.list_url = reverse('task-list-create')

    def test_create_and_list_task(self):
        data = {'title': 'Buy milk', 'description': '2 liters'}
        create_res = self.client.post(self.list_url, data, format='json')
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)

        list_res = self.client.get(self.list_url)
        self.assertEqual(list_res.status_code, status.HTTP_200_OK)
        self.assertEqual(len(list_res.data), 1)
