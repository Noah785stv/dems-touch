from django.shortcuts import render, redirect
from .models import Project, Contact
from .forms import ContactForm
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import HttpResponse
from django.contrib.auth.models import User # Pour gérer les utilisateurs

def home(request):
    # On récupère UNIQUEMENT les projets "À la une" (Featured) pour le carrousel
    # On limite à 5 projets maximum
    projects = Project.objects.filter(is_featured=True).order_by('-date_created')[:5]
    return render(request, 'index.html', {'projects': projects})

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})

def all_projects(request):
    # 1. Récupération des paramètres URL (ex: ?q=portrait&order=oldest)
    search_query = request.GET.get('q', '')
    order_by = request.GET.get('order', 'newest')

    # 2. On part de TOUS les projets
    projects_list = Project.objects.all()

    # 3. Filtrage par Recherche (Titre ou Description)
    if search_query:
        projects_list = projects_list.filter(
            Q(title__icontains=search_query) | Q(description__icontains=search_query)
        )

    # 4. Tri par Date
    if order_by == 'oldest':
        projects_list = projects_list.order_by('date_created') # Plus vieux en premier
    else:
        projects_list = projects_list.order_by('-date_created') # Plus récent en premier (défaut)

    # 5. Pagination (6 par page)
    paginator = Paginator(projects_list, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'projects': page_obj,
        'search_query': search_query,
        'current_order': order_by,
    }
    return render(request, 'projects.html', context)

def philosophie(request):
    return render(request, 'philosophie.html')


def create_admin_temp(request):
    # On vérifie si l'admin existe déjà pour éviter les erreurs
    if not User.objects.filter(username='admin').exists():
        # Change 'TonMotDePasse' par le mot de passe que tu veux !
        User.objects.create_superuser('chancelier-supreme', 'noah.mathey@gmail.com', '123caca-supreme78500')
        return HttpResponse("<h1>✅ Super Admin créé ! Tu peux aller te connecter sur /admin</h1>")
    else:
        return HttpResponse("<h1>L'admin existe déjà.</h1>")