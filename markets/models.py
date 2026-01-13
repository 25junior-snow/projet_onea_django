from django.db import models

class Marche(models.Model):
    numero_marche = models.CharField(max_length=100)
    objet = models.TextField()
    montant = models.DecimalField(max_digits=15, decimal_places=2)
    date_signature = models.DateField()
    statut = models.CharField(
        max_length=20,
        choices=[
            ('valide', 'Validé'),
            ('execute', 'Exécuté'),
            ('resilie', 'Résilié'),
        ],
        default='valide'
    )

    def __str__(self):
        return self.numero_marche
