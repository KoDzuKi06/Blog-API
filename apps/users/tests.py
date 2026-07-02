from unittest.mock import patch

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class UserRegistrationTests(APITestCase):
    def test_register_triggers_welcome_email_task(self):
        with patch('apps.users.serialaizers.send_welcome_email_task.delay') as mock_delay:
            response = self.client.post(
                reverse('user-create'),
                {'email': 'new.user@example.com', 'password': 'StrongPass123!'},
                format='json',
            )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        mock_delay.assert_called_once_with('new.user@example.com')
