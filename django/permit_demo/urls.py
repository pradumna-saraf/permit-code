from django.urls import path
from . import views  # Correct the import

urlpatterns = [
    path("", views.root),
    path("register", views.register),
    path("posts", views.posts),
]