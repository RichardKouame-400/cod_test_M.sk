from django.test import TestCase, Client
from django.urls import reverse
from .models import Contact

class ContactReducedTest(TestCase):
    """Tests réduits pour l'application Contact"""
    
    def setUp(self):
        self.client = Client()

    def test_contact_creation(self):
        """Vérifie la création d'un message de contact en base de données"""
        contact = Contact.objects.create(
            nom="Jean Kouassi",
            sujet="Question",
            email="jean@example.com",
            message="Bonjour"
        )
        self.assertEqual(contact.nom, "Jean Kouassi")
        self.assertTrue(contact.status)

    def test_contact_form_submission(self):
        """Vérifie la soumission du formulaire de contact via la vue"""
        data = {
            'nom': 'Test User',
            'sujet': 'Test Subject',
            'email': 'test@example.com',
            'messages': 'Test message content'
        }
        # Utilisation de content_type='application/json' car la vue attend du JSON
        import json
        response = self.client.post(reverse('post_contact'), data=json.dumps(data), content_type='application/json')
        self.assertEqual(Contact.objects.count(), 1)
        self.assertEqual(Contact.objects.first().nom, 'Test User')
