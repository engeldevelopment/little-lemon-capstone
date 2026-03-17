from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase, APIClient

from restaurant.models import Menu


class MenuTestCase(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='test',
            email='test@littlelemon.com',
            password='admin.admin',
        )

        self.token = Token.objects.create(user=self.user)


    def test_cannot_create_a_menu_without_authentication(self):
        response = self.client.post(
            '/restaurant/menu/items',
        )

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_can_create_a_menu(self):
        response = self.client.post(
            '/restaurant/menu/items',
            data={
                'title': 'test',
                'price': 100,
                'inventory': 100,
            },
            headers={
                'Authorization': 'Token {}'.format(self.token.key)
            }
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(1, Menu.objects.count())


