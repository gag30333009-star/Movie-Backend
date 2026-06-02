from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_favourite, name='add_favourite'),
    path('list/', views.get_favourites, name='get_favourites'),
    path('remove/<int:favourite_id>/', views.remove_favourite, name='remove_favourite'),
]