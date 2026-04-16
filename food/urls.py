from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('donor/', views.donor_dashboard, name='donor_dashboard'),
    path('ngo/', views.ngo_dashboard, name='ngo_dashboard'),
    path('add-food/', views.add_food, name='add_food'),
    path('my-food/', views.my_food, name='my_food'),
    path('food/<int:food_id>/', views.food_detail, name='food_detail'),
    path('food/<int:food_id>/delete/', views.delete_food, name='delete_food'),
    path('available-food/', views.available_food, name='available_food'),
]
