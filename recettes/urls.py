from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('recettes/', views.liste_recettes, name='liste_recettes'),
    path('recettes/<int:pk>/', views.detail_recette, name='detail_recette'),
    path('recettes/ajouter/', views.ajouter_recette, name='ajouter_recette'),
    path('recettes/<int:pk>/modifier/', views.modifier_recette, name='modifier_recette'),
    path('tableau-bord/', views.tableau_bord, name='tableau_bord'),
    path('recettes/<int:pk>/toggle-favori/', views.toggle_favori, name='toggle_favori'),
    path('mes-favoris/', views.mes_favoris, name='mes_favoris'),
]