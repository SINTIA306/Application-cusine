from django.contrib import admin
from .models import Categorie, Recette, Commentaire, Favori

@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ['nom', 'description']
    search_fields = ['nom']

@admin.register(Recette)
class RecetteAdmin(admin.ModelAdmin):
    list_display = ['titre', 'categorie', 'difficulte', 'auteur', 'date_creation']
    list_filter = ['categorie', 'difficulte', 'date_creation']
    search_fields = ['titre', 'description', 'ingredients']
    date_hierarchy = 'date_creation'

@admin.register(Commentaire)
class CommentaireAdmin(admin.ModelAdmin):
    list_display = ['recette', 'auteur', 'note', 'date_creation']
    list_filter = ['note', 'date_creation']

@admin.register(Favori)
class FavoriAdmin(admin.ModelAdmin):
    list_display = ['utilisateur', 'recette', 'date_ajout']
    list_filter = ['date_ajout']
    search_fields = ['utilisateur__username', 'recette__titre']