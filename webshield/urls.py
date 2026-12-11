from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="search", permanent=False)),
    path("", include("posts.urls")),
    path("", include("accounts.urls")),
    path("", include("adminpanel.urls")),
]
