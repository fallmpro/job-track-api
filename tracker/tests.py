from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Company, FollowUp, JobApplication

User = get_user_model()
PASSWORD = "MotDePasse123!"


class TrackerAPITests(APITestCase):
    def setUp(self):
        self.alice = User.objects.create_user("alice", "alice@test.fr", PASSWORD)
        self.bob = User.objects.create_user("bob", "bob@test.fr", PASSWORD)

        self.alice_company = Company.objects.create(owner=self.alice, name="Acme")
        self.bob_company = Company.objects.create(owner=self.bob, name="Globex")
        self.bob_application = JobApplication.objects.create(
            owner=self.bob, company=self.bob_company, position="Dev Python"
        )

        # Par défaut, les requêtes sont faites en tant qu'Alice
        self.client.force_authenticate(user=self.alice)

    def create_alice_application(self, position="Dev Django"):
        return JobApplication.objects.create(
            owner=self.alice, company=self.alice_company, position=position
        )

    # --- Authentification ---

    def test_api_requires_authentication(self):
        self.client.force_authenticate(user=None)

        response = self.client.get(reverse("application-list"))

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    # --- Candidatures ---

    def test_create_application_sets_owner_and_default_status(self):
        data = {"company": self.alice_company.id, "position": "Dev Django"}

        response = self.client.post(reverse("application-list"), data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        application = JobApplication.objects.get(id=response.json()["id"])
        self.assertEqual(application.owner, self.alice)
        self.assertEqual(application.status, JobApplication.Status.TO_APPLY)

    def test_list_only_returns_own_applications(self):
        self.create_alice_application()

        response = self.client.get(reverse("application-list"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        positions = [item["position"] for item in response.json()]
        self.assertEqual(positions, ["Dev Django"])

    def test_cannot_read_other_user_application(self):
        url = reverse("application-detail", args=[self.bob_application.id])

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_cannot_delete_other_user_application(self):
        url = reverse("application-detail", args=[self.bob_application.id])

        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertTrue(JobApplication.objects.filter(id=self.bob_application.id).exists())

    def test_cannot_use_other_user_company(self):
        data = {"company": self.bob_company.id, "position": "Dev Django"}

        response = self.client.post(reverse("application-list"), data, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("company", response.json())

    # --- Entreprises ---

    def test_duplicate_company_name_is_rejected(self):
        response = self.client.post(
            reverse("company-list"), {"name": "acme"}, format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("name", response.json())

    # --- Relances ---

    def test_cannot_add_follow_up_to_other_user_application(self):
        data = {"application": self.bob_application.id, "date": "2026-12-01"}

        response = self.client.post(reverse("follow-up-list"), data, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("application", response.json())

    def test_follow_ups_are_included_in_application(self):
        application = self.create_alice_application()
        FollowUp.objects.create(application=application, date="2026-12-01")

        response = self.client.get(reverse("application-detail", args=[application.id]))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.json()["follow_ups"]), 1)