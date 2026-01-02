from django import forms
from .models import Recette, Commentaire

class RecetteForm(forms.ModelForm):
    class Meta:
        model = Recette
        fields = ['titre', 'description', 'ingredients', 'instructions', 
                  'temps_preparation', 'temps_cuisson', 'portions', 
                  'difficulte', 'categorie', 'image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'ingredients': forms.Textarea(attrs={'rows': 8, 'class': 'form-control'}),
            'instructions': forms.Textarea(attrs={'rows': 10, 'class': 'form-control'}),
            'titre': forms.TextInput(attrs={'class': 'form-control'}),
            'temps_preparation': forms.NumberInput(attrs={'class': 'form-control'}),
            'temps_cuisson': forms.NumberInput(attrs={'class': 'form-control'}),
            'portions': forms.NumberInput(attrs={'class': 'form-control'}),
            'difficulte': forms.Select(attrs={'class': 'form-control'}),
            'categorie': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'titre': 'Titre de la recette',
            'description': 'Description',
            'ingredients': 'Ingrédients (un par ligne)',
            'instructions': 'Instructions',
            'temps_preparation': 'Temps de préparation (minutes)',
            'temps_cuisson': 'Temps de cuisson (minutes)',
            'portions': 'Nombre de portions',
            'difficulte': 'Difficulté',
            'categorie': 'Catégorie',
            'image': 'Image de la recette',
        }

class CommentaireForm(forms.ModelForm):
    class Meta:
        model = Commentaire
        fields = ['contenu', 'note']
        widgets = {
            'contenu': forms.Textarea(attrs={'rows': 4, 'class': 'form-control', 'placeholder': 'Votre commentaire...'}),
            'note': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'contenu': 'Votre commentaire',
            'note': 'Note (sur 5)',
        }