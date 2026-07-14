from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Booking, Menu


class MenuItemsTests(APITestCase):
    def test_get_all_menu_items(self):
        Menu.objects.create(name='Greek Salad', price=12.99, menu_item_description='Fresh salad')
        response = self.client.get(reverse('menu-items'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_create_menu_item_requires_auth(self):
        response = self.client.post(
            reverse('menu-items'),
            {'name': 'Bruschetta', 'price': 8.5, 'menu_item_description': 'Toasted bread'},
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class BookingTests(APITestCase):
    def test_get_all_bookings(self):
        Booking.objects.create(name='Mario', no_of_guests=4, booking_date='2026-07-20T19:00:00Z')
        response = self.client.get(reverse('bookings'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)


class UserRegistrationTests(APITestCase):
    def test_register_new_user(self):
        response = self.client.post(
            reverse('register'),
            {'username': 'testuser', 'email': 'test@example.com', 'password': 'strongpassword123'},
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('token', response.data)
