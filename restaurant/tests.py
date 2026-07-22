from django.test import TestCase
from rest_framework.test import APIClient
from django.contrib.auth.models import User
from restaurant.models import Menu, Booking


class MenuTest(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.menu = Menu.objects.create(
            title="Greek Salad",
            price=12,
            inventory=10
        )

    def test_get_menu(self):
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, 200)


class BookingTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="Test@12345"
        )

        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

        Booking.objects.create(
           name="Avilash maharana",
           no_of_guests=4,
           booking_date="2026-07-25",
           booking_time="00:00:00"
)

    def test_get_booking(self):
        response = self.client.get('/api/bookings/')
        self.assertEqual(response.status_code, 200)