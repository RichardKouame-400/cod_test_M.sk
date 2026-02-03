from django.test import TestCase, Client
from django.contrib.auth.models import User
from .models import (
    CategorieEtablissement, CategorieProduit, Etablissement,
    Produit
)

class ShopReducedTest(TestCase):
    """Tests réduits pour l'application Shop"""
    
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username="vendor", password="password123")
        self.cat_etab = CategorieEtablissement.objects.create(nom="Alimentation", description="Desc")
        self.cat_prod = CategorieProduit.objects.create(nom="Fruits", description="Desc", categorie=self.cat_etab)
        self.etablissement = Etablissement.objects.create(
            user=self.user,
            nom="Ma Boutique",
            categorie=self.cat_etab,
            nom_du_responsable="Jean",
            prenoms_duresponsable="Dupont",
            adresse="Abidjan",
            pays="CI",
            contact_1="0102030405",
            email="boutique@test.com"
        )
        self.produit = Produit.objects.create(
            nom="Pomme", prix=500, quantite=100,
            categorie=self.cat_prod, etablissement=self.etablissement
        )

    def test_produit_creation_valide(self):
        """Vérifie la création d'un produit"""
        self.assertEqual(self.produit.nom, "Pomme")
        self.assertEqual(self.produit.prix, 500)

    def test_deals_page_loads(self):
        """Vérifie que la page des deals s'affiche correctement"""
        response = self.client.get('/deals/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.produit.nom)
