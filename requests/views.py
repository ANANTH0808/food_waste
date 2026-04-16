from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from food.models import Food
from .models import FoodRequest


@login_required
def request_food(request, food_id):
    if not request.user.is_ngo():
        messages.error(request, 'Only NGOs can request food.')
        return redirect('home')

    food = get_object_or_404(Food, id=food_id)

    if food.status != 'available':
        messages.warning(request, 'This food is no longer available.')
        return redirect('available_food')

    if FoodRequest.objects.filter(food=food, ngo=request.user).exists():
        messages.info(request, 'You have already requested this item.')
        return redirect('available_food')

    note = request.POST.get('note', '').strip()
    FoodRequest.objects.create(food=food, ngo=request.user, note=note)
    food.status = 'requested'
    food.save()

    # Notify the donor via email (console backend during dev)
    send_mail(
        subject='Someone requested your food listing',
        message=(
            f'Hi {food.donor.username},\n\n'
            f'"{food.food_name}" has been requested by {request.user.organization_name or request.user.username}.\n'
            f'Log in to review and accept or reject the request.\n\n'
            f'— FeedForward Team'
        ),
        from_email=None,
        recipient_list=[food.donor.email],
        fail_silently=True,
    )

    messages.success(request, f'Request sent for "{food.food_name}". The donor will be notified.')
    return redirect('available_food')


@login_required
def view_requests(request):
    if not request.user.is_donor():
        return redirect('ngo_dashboard')
    reqs = FoodRequest.objects.filter(food__donor=request.user).select_related('food', 'ngo')
    return render(request, 'requests/view_requests.html', {'requests': reqs})


@login_required
def update_request(request, request_id, action):
    food_request = get_object_or_404(FoodRequest, id=request_id)

    if request.user != food_request.food.donor:
        messages.error(request, 'You are not authorized to update this request.')
        return redirect('view_requests')

    if food_request.status != 'pending':
        messages.warning(request, 'This request has already been processed.')
        return redirect('view_requests')

    if action == 'accept':
        food_request.status = 'accepted'
        food_request.food.status = 'donated'
        food_request.food.save()
        send_mail(
            subject='Your food request has been accepted!',
            message=(
                f'Hi {food_request.ngo.username},\n\n'
                f'Great news! Your request for "{food_request.food.food_name}" was accepted.\n'
                f'Pickup address: {food_request.food.pickup_location}\n\n'
                f'— FeedForward Team'
            ),
            from_email=None,
            recipient_list=[food_request.ngo.email],
            fail_silently=True,
        )
        messages.success(request, 'Request accepted. The NGO has been notified.')
    elif action == 'reject':
        food_request.status = 'rejected'
        food_request.food.status = 'available'
        food_request.food.save()
        messages.info(request, 'Request rejected. The listing is available again.')
    else:
        messages.error(request, 'Invalid action.')
        return redirect('view_requests')

    food_request.save()
    return redirect('view_requests')


@login_required
def my_requests(request):
    if not request.user.is_ngo():
        return redirect('donor_dashboard')
    reqs = FoodRequest.objects.filter(ngo=request.user).select_related('food', 'food__donor')
    return render(request, 'requests/my_requests.html', {'requests': reqs})
