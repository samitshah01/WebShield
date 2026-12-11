from django.urls import path
from . import views

urlpatterns = [
    path("admin-panel/", views.index, name="admin_index"),
    path(
        "admin-panel/comments/<int:comment_id>/delete/",
        views.delete_comment,
        name="delete_comment",
    ),
]
