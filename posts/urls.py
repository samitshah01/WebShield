from django.urls import path
from . import views

urlpatterns = [
    path("search/", views.search, name="search"),
    path("posts/<int:post_id>/", views.detail, name="detail"),
]
