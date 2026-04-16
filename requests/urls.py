from django.urls import path
from . import views

urlpatterns = [
    path('request/<int:food_id>/', views.request_food, name='request_food'),
    path('view-requests/', views.view_requests, name='view_requests'),
    path('update-request/<int:request_id>/<str:action>/', views.update_request, name='update_request'),
    path('my-requests/', views.my_requests, name='my_requests'),
]
