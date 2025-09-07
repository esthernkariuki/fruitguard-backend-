from django.test import TestCase
from .models import Users

class UsersModelTest(TestCase):
    def setUp(self):
        Users.objects.create(
            first_name="Test",
            last_name="User",
            phone_number="1234567890",
            email="testuser@example.com",
            user_type="farmer"
        )

    def test_user_creation(self):
        user = Users.objects.get(email="testuser@example.com")
        self.assertEqual(user.first_name, "Test")
        self.assertEqual(user.user_type, "farmer")
