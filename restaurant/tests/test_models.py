from django.core import exceptions
from django.test import TestCase

from ..models import Menu


class MenuTestCase(TestCase):
    def test_cannot_create_a_menu_with_invalid_data(self):
        with self.assertRaises(exceptions.ValidationError) as context:
            menu = Menu(
                title='test',
                price=100,
                inventory=-100,
            )
            menu.full_clean()

        self.assertEqual("Cannot be negative", context.exception.messages[0])

    def test_can_create_a_menu_with_valid_data(self):
        menu = Menu.objects.create(
            title='test',
            price=100,
            inventory=100,
        )
        self.assertQuerySetEqual(Menu.objects.all(), [menu])
