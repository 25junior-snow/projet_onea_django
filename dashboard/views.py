from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from markets.models import Marche

@login_required
def dashboard_view(request):
    print("USER:", request.user, "AUTHENTICATED:", request.user.is_authenticated)
    
    total_valides = Marche.objects.filter(statut='valide').count()
    total_executes = Marche.objects.filter(statut='execute').count()
    total_resilies = Marche.objects.filter(statut='resilie').count()

    context = {
        'total_valides': total_valides,
        'total_executes': total_executes,
        'total_resilies': total_resilies,
    }

    return render(request, 'dashboard.html', context)