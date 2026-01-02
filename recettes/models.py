from django.db import models
from django.contrib.auth.models import User

class Categorie(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.nom
    
    class Meta:
        verbose_name = "Catégorie"

class Recette(models.Model):
    DIFFICULTE_CHOICES = [
        ('facile', 'Facile'),
        ('moyen', 'Moyen'),
        ('difficile', 'Difficile'),
    ]
    
    titre = models.CharField(max_length=200)
    description = models.TextField()
    ingredients = models.TextField(help_text="Un ingrédient par ligne")
    instructions = models.TextField()
    temps_preparation = models.IntegerField(help_text="En minutes")
    temps_cuisson = models.IntegerField(help_text="En minutes")
    portions = models.IntegerField(default=4)
    difficulte = models.CharField(max_length=10, choices=DIFFICULTE_CHOICES)
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE, related_name='recettes')
    auteur = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='recettes/', blank=True, null=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.titre
    
    class Meta:
        ordering = ['-date_creation']

class Commentaire(models.Model):
    recette = models.ForeignKey(Recette, on_delete=models.CASCADE, related_name='commentaires')
    auteur = models.ForeignKey(User, on_delete=models.CASCADE)
    contenu = models.TextField()
    note = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    date_creation = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Commentaire de {self.auteur.username} sur {self.recette.titre}"
    
    class Meta:
        ordering = ['-date_creation']

class Favori(models.Model):
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favoris')
    recette = models.ForeignKey(Recette, on_delete=models.CASCADE, related_name='favoris')
    date_ajout = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('utilisateur', 'recette')
        ordering = ['-date_ajout']
        verbose_name = "Favori"
        verbose_name_plural = "Favoris"
    
    def __str__(self):
        return f"{self.utilisateur.username} - {self.recette.titre}"