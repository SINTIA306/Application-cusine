from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Avg, Count
from django.http import JsonResponse
from .models import Recette, Categorie, Commentaire, Favori
from .forms import RecetteForm, CommentaireForm

def accueil(request):
    recettes_recentes = Recette.objects.all()[:6]
    categories = Categorie.objects.all()
    context = {
        'recettes_recentes': recettes_recentes,
        'categories': categories,
    }
    return render(request, 'recettes/accueil.html', context)

def liste_recettes(request):
    recettes = Recette.objects.all()
    
    # Filtrage par catégorie
    categorie_id = request.GET.get('categorie')
    if categorie_id:
        recettes = recettes.filter(categorie_id=categorie_id)
    
    # Filtrage par difficulté
    difficulte = request.GET.get('difficulte')
    if difficulte:
        recettes = recettes.filter(difficulte=difficulte)
    
    # Recherche
    q = request.GET.get('q')
    if q:
        recettes = recettes.filter(
            Q(titre__icontains=q) | 
            Q(description__icontains=q) | 
            Q(ingredients__icontains=q)
        )
    
    categories = Categorie.objects.all()
    context = {
        'recettes': recettes,
        'categories': categories,
    }
    return render(request, 'recettes/liste_recettes.html', context)

def detail_recette(request, pk):
    recette = get_object_or_404(Recette, pk=pk)
    commentaires = recette.commentaires.all()
    note_moyenne = commentaires.aggregate(Avg('note'))['note__avg']
    
    # Vérifier si l'utilisateur a mis cette recette en favori
    is_favori = False
    if request.user.is_authenticated:
        is_favori = Favori.objects.filter(utilisateur=request.user, recette=recette).exists()
    
    if request.method == 'POST' and request.user.is_authenticated:
        form = CommentaireForm(request.POST)
        if form.is_valid():
            commentaire = form.save(commit=False)
            commentaire.recette = recette
            commentaire.auteur = request.user
            commentaire.save()
            return redirect('detail_recette', pk=pk)
    else:
        form = CommentaireForm()
    
    context = {
        'recette': recette,
        'commentaires': commentaires,
        'note_moyenne': note_moyenne,
        'form': form,
        'is_favori': is_favori,
    }
    return render(request, 'recettes/detail_recette.html', context)

@login_required
def ajouter_recette(request):
    if request.method == 'POST':
        form = RecetteForm(request.POST, request.FILES)
        if form.is_valid():
            recette = form.save(commit=False)
            recette.auteur = request.user
            recette.save()
            return redirect('detail_recette', pk=recette.pk)
    else:
        form = RecetteForm()
    
    return render(request, 'recettes/ajouter_recette.html', {'form': form})

@login_required
def modifier_recette(request, pk):
    recette = get_object_or_404(Recette, pk=pk)
    
    if recette.auteur != request.user:
        return redirect('detail_recette', pk=pk)
    
    if request.method == 'POST':
        form = RecetteForm(request.POST, request.FILES, instance=recette)
        if form.is_valid():
            form.save()
            return redirect('detail_recette', pk=pk)
    else:
        form = RecetteForm(instance=recette)
    
    return render(request, 'recettes/modifier_recette.html', {'form': form, 'recette': recette})

@login_required
def tableau_bord(request):
    user = request.user
    
    # Statistiques de l'utilisateur
    mes_recettes = Recette.objects.filter(auteur=user)
    total_recettes = mes_recettes.count()
    total_commentaires = Commentaire.objects.filter(auteur=user).count()
    
    # Recettes par catégorie
    recettes_par_categorie = mes_recettes.values('categorie__nom').annotate(
        count=Count('id')
    ).order_by('-count')
    
    # Mes recettes les mieux notées
    recettes_notees = mes_recettes.annotate(
        note_moyenne=Avg('commentaires__note'),
        nb_commentaires=Count('commentaires')
    ).filter(nb_commentaires__gt=0).order_by('-note_moyenne')[:5]
    
    # Mes dernières recettes
    dernieres_recettes = mes_recettes.order_by('-date_creation')[:5]
    
    # Mes derniers commentaires
    derniers_commentaires = Commentaire.objects.filter(auteur=user).order_by('-date_creation')[:5]
    
    context = {
        'total_recettes': total_recettes,
        'total_commentaires': total_commentaires,
        'recettes_par_categorie': recettes_par_categorie,
        'recettes_notees': recettes_notees,
        'dernieres_recettes': dernieres_recettes,
        'derniers_commentaires': derniers_commentaires,
    }
    
    return render(request, 'recettes/tableau_bord.html', context)

@login_required
def toggle_favori(request, pk):
    recette = get_object_or_404(Recette, pk=pk)
    favori, created = Favori.objects.get_or_create(
        utilisateur=request.user,
        recette=recette
    )
    
    if not created:
        favori.delete()
        message = "Recette retirée des favoris"
        is_favori = False
    else:
        message = "Recette ajoutée aux favoris"
        is_favori = True
    
    # Si la requête est AJAX
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'message': message,
            'is_favori': is_favori
        })
    
    # Sinon redirection
    return redirect('detail_recette', pk=pk)

@login_required
def mes_favoris(request):
    favoris = Favori.objects.filter(utilisateur=request.user).select_related('recette')
    
    context = {
        'favoris': favoris,
    }
    
    return render(request, 'recettes/mes_favoris.html', context)