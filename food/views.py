from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import get_user_model
from .models import Food
from .forms import FoodForm

User = get_user_model()


def home(request):
    if request.user.is_authenticated:
        if request.user.role == 'donor':
            return redirect('donor_dashboard')
        return redirect('ngo_dashboard')

    stats = {
        'meals_shared': Food.objects.filter(status='donated').count(),
        'donors': User.objects.filter(role='donor').count(),
        'ngos': User.objects.filter(role='ngo').count(),
    }
    return render(request, 'home.html', {'stats': stats})


@login_required
def donor_dashboard(request):
    if not request.user.is_donor():
        return redirect('ngo_dashboard')

    listings = Food.objects.filter(donor=request.user)
    stats = {
        'total': listings.count(),
        'available': listings.filter(status='available').count(),
        'requested': listings.filter(status='requested').count(),
        'donated': listings.filter(status='donated').count(),
    }
    recent = listings[:5]
    return render(request, 'food/donor_dashboard.html', {'stats': stats, 'recent': recent})


@login_required
def ngo_dashboard(request):
    if not request.user.is_ngo():
        return redirect('donor_dashboard')

    from requests.models import FoodRequest
    my_requests = FoodRequest.objects.filter(ngo=request.user)
    stats = {
        'available_now': Food.objects.filter(status='available').count(),
        'my_total': my_requests.count(),
        'pending': my_requests.filter(status='pending').count(),
        'accepted': my_requests.filter(status='accepted').count(),
    }
    recent = my_requests.select_related('food', 'food__donor')[:5]
    return render(request, 'food/ngo_dashboard.html', {'stats': stats, 'recent': recent})


@login_required
def add_food(request):
    if not request.user.is_donor():
        messages.error(request, 'Only donors can add food listings.')
        return redirect('ngo_dashboard')

    if request.method == 'POST':
        form = FoodForm(request.POST)
        if form.is_valid():
            food = form.save(commit=False)
            food.donor = request.user
            food.save()
            messages.success(request, f'"{food.food_name}" has been listed successfully.')
            return redirect('my_food')
    else:
        form = FoodForm()

    return render(request, 'food/add_food.html', {'form': form})


@login_required
def my_food(request):
    if not request.user.is_donor():
        return redirect('ngo_dashboard')
    foods = Food.objects.filter(donor=request.user)
    return render(request, 'food/my_food.html', {'foods': foods})


@login_required
def food_detail(request, food_id):
    food = get_object_or_404(Food, id=food_id)
    return render(request, 'food/food_detail.html', {'food': food})


@login_required
def delete_food(request, food_id):
    food = get_object_or_404(Food, id=food_id, donor=request.user)
    if request.method == 'POST':
        if food.status != 'available':
            messages.warning(request, 'Only available listings can be removed.')
        else:
            food.delete()
            messages.success(request, f'"{food.food_name}" has been removed.')
    return redirect('my_food')


@login_required
def available_food(request):
    if not request.user.is_ngo():
        messages.error(request, 'Only NGOs can browse available food.')
        return redirect('donor_dashboard')

    foods = Food.objects.filter(status='available').select_related('donor')

    search = request.GET.get('q', '').strip()
    food_type = request.GET.get('type', '').strip()

    if search:
        foods = foods.filter(food_name__icontains=search)
    if food_type in ('veg', 'non-veg'):
        foods = foods.filter(food_type=food_type)

    return render(request, 'food/available_food.html', {
        'foods': foods,
        'search': search,
        'food_type': food_type,
    })
