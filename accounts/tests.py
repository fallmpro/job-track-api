from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

User = get_user_model()
PASSWORD = "MotDePasse123!"


class RegisterTests(APITestCase):
    def test_register_creates_user_with_hashed_password(self):
        data = {"username": "alice", "email": "alice@test.fr", "password": PASSWORD}
        response = self.client.post(reverse("register"), data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertNotIn("password", response.json())
        user = User.objects.get(username="alice")
        self.assertNotEqual(user.password, PASSWORD)
        self.assertTrue(user.check_password(PASSWORD))

    def test_register_rejects_duplicate_email(self):
        User.objects.create_user("bob", "alice@test.fr", PASSWORD)
        data = {"username": "alice", "email": "ALICE@test.fr", "password": PASSWORD}
        response = self.client.post(reverse("register"), data, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("email", response.json())

    def test_register_rejects_weak_password(self):
        data = {"username": "alice", "email": "alice@test.fr", "password": "123"}
        response = self.client.post(reverse("register"), data, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("password", response.json())


class TokenTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user("alice", "alice@test.fr", PASSWORD)

    def get_tokens(self, password=PASSWORD):
        data = {"username": "alice", "password": password}
        return self.client.post(reverse("token_obtain_pair"), data, format="json")

    def test_login_returns_access_and_refresh_tokens(self):
        response = self.get_tokens()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.json())
        self.assertIn("refresh", response.json())

    def test_login_with_wrong_password_fails(self):
        response = self.get_tokens(password="mauvais")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_me_requires_authentication(self):
        response = self.client.get(reverse("me"))

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_me_returns_current_user_with_token(self):
        access = self.get_tokens().json()["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access}")

        response = self.client.get(reverse("me"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json()["username"], "alice")