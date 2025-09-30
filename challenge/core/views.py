from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.utils import timezone

from .forms import SignUpForm, ChallengeForm
from .models import User, Challenge, AcceptedChallenge

def dashboard(request):
    """
    Landing page (first page): summary at center + CONTINUE → signup
    """
    return render(request, 'core/dashboard.html')

def signup(request):
    """
    Public signup; always creates a regular user (is_admin=False).
    Superusers/staff should be created via createsuperuser or admin.
    """
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_admin = False  # force regular
            user.save()
            login(request, user)
            return redirect('base_page')
    else:
        form = SignUpForm()
    return render(request, 'core/signup.html', {'form': form})

@login_required
def base_page(request):
    """
    Main app page for ALL logged-in users.
    Shows two actions: Create Challenge, Accept Challenge.
    """
    return render(request, 'core/base_page.html')

@login_required
def create_challenge(request):
    """
    Admin-only page to create challenges.
    Allow either custom is_admin OR Django staff/superuser.
    """
    if not (request.user.is_admin or request.user.is_staff or request.user.is_superuser):
        return HttpResponseForbidden("Admins only.")

    if request.method == 'POST':
        form = ChallengeForm(request.POST, request.FILES)
        if form.is_valid():
            ch = form.save(commit=False)
            ch.created_by = request.user
            ch.save()
            return redirect('base_page')
    else:
        form = ChallengeForm()
    return render(request, 'core/create_challenge.html', {'form': form})

@login_required
def accept_challenge(request):
    """
    List challenges the current user hasn't accepted yet; accept on POST.
    """
    # Challenges user has not accepted yet
    accepted_ids = AcceptedChallenge.objects.filter(user=request.user).values_list('challenge_id', flat=True)
    available = Challenge.objects.exclude(id__in=list(accepted_ids)).order_by('-created_at')

    if request.method == 'POST':
        challenge_id = request.POST.get('challenge_id')
        challenge = get_object_or_404(Challenge, id=challenge_id)
        # Create acceptance if not existing
        AcceptedChallenge.objects.get_or_create(user=request.user, challenge=challenge)
        return redirect('base_page')

    return render(request, 'core/accept_challenge.html', {'challenges': available})
