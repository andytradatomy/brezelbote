from django.urls import path

from bakery import views

urlpatterns = [
    path("api/bakes/", views.bakes),
    path("api/preorders/", views.preorders),
]
