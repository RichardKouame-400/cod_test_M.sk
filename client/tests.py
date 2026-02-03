from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from customer.models import Customer
from django.core.files.uploadedfile import SimpleUploadedFile

class ClientReducedTest(TestCase):
    """Tests réduits pour l'application Client"""
    
    def setUp(self):
        self.client = Client()
        # Création d'une image factice pour éviter les erreurs .url en template
        self.dummy_image = SimpleUploadedFile(
            name='test_image.jpg',
            content=b'\x47\x49\x46\x38\x39\x61\x01\x00\x01\x00\x80\x00\x00\x05\x04\x04\x00\x00\x00\x2c\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02\x44\x01\x00\x3b',
            content_type='image/jpeg'
        )
        self.user = User.objects.create_user(username="client1", password="password123")
        self.customer = Customer.objects.create(user=self.user, adresse="Add", contact_1="123", photo=self.dummy_image)

    def test_profil_page_loads(self):
        """Vérifie le chargement de la page profil pour un utilisateur connecté"""
        self.client.login(username='client1', password='password123')
        response = self.client.get(reverse('profil'))
        self.assertEqual(response.status_code, 200)

    def test_security_requires_login(self):
        """Vérifie que l'accès au profil nécessite d'être connecté"""
        self.client.logout()
        response = self.client.get(reverse('profil'))
        self.assertEqual(response.status_code, 302)
