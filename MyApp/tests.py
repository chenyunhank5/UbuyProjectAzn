from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class RegistrationPasswordTests(TestCase):
    def test_numeric_password_can_register(self):
        response = self.client.post(
            f"{reverse('register')}?lang=en",
            {
                'username': 'numeric_password_user',
                'phone': '501234567',
                'password': '123123',
                'confirm_password': '123123',
                'invite_code': '',
            },
        )

        self.assertEqual(response.status_code, 302)
        user = User.objects.get(username='numeric_password_user')
        self.assertTrue(user.check_password('123123'))
