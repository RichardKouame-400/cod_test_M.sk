from django.test import TestCase, Client
from django.contrib.auth.models import User
from .models import Customer

class CustomerReducedTest(TestCase):
    """Tests réduits pour l'application Customer"""
    
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username="client", password="password123")
        self.customer = Customer.objects.create(user=self.user, adresse="Abidjan", contact_1="123")

    def test_customer_creation(self):
        """Vérifie la création d'un profil client"""
        self.assertEqual(self.customer.user.username, "client")
        self.assertTrue(self.customer.status)

    def test_user_can_login(self):
        """Vérifie l'authentification de l'utilisateur"""
        logged_in = self.client.login(username='client', password='password123')
        self.assertTrue(logged_in)
