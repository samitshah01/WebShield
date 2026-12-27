from django.conf import settings
from django.contrib.auth import authenticate, get_user_model, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from django.http import HttpResponseForbidden, HttpResponseNotAllowed
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.csrf import csrf_exempt
from .forms import LoginForm, PasswordForm, ProfileForm, RegisterForm
from .models import Profile

User = get_user_model()


def baseline_csrf_exempt(view):
    """Disable CSRF only for the intentionally vulnerable variant."""
    return csrf_exempt(view) if settings.BASELINE else view


def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = User.objects.create_user(
            form.cleaned_data["username"],
            form.cleaned_data["email"],
            form.cleaned_data["password"],
        )
        Profile.objects.create(user=user, display_name=user.username)
        login(request, user)
        return redirect("search")
    return render(request, "accounts/register.html", {"form": form})


def login_view(request):
    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        u, p = form.cleaned_data["username"], form.cleaned_data["password"]
        if settings.BASELINE:
            from django.db import connection

            with connection.cursor() as c:
                c.execute(f"SELECT id, password FROM auth_user WHERE username = '{u}'")
                row = c.fetchone()
            user = (
                User.objects.filter(pk=row[0]).first()
                if row and check_password(p, row[1])
                else None
            )
        else:
            user = authenticate(request, username=u, password=p)
        if user:
            login(request, user)
            return redirect("search")
        form.add_error(None, "Invalid credentials.")
    return render(request, "accounts/login.html", {"form": form})


def logout_view(request):
    if not settings.BASELINE and request.method != "POST":
        return HttpResponseNotAllowed(["POST"])
    logout(request)
    return redirect("login")


@login_required
def edit_profile(request, profile_id):
    profile = get_object_or_404(Profile, pk=profile_id)
    if not settings.BASELINE and profile.user_id != request.user.id:
        return HttpResponseForbidden("Forbidden")
    if not settings.BASELINE:
        form = ProfileForm(request.POST or None, instance=profile)
        if request.method == "POST" and form.is_valid():
            form.save()
            return redirect("edit_profile", profile_id=profile.id)
        return render(request, "accounts/profile.html", {"form": form, "profile": profile})
    if request.method == "POST":
        profile.display_name = request.POST.get("display_name", "")
        profile.bio = request.POST.get("bio", "")
        profile.save()
        return redirect("edit_profile", profile_id=profile.id)
    return render(request, "accounts/profile.html", {"profile": profile})


@login_required
@baseline_csrf_exempt
def change_password(request):
    form = PasswordForm(request.POST or None, user=request.user)
    if (
        request.method == "POST"
        and form.is_valid()
        and request.user.check_password(form.cleaned_data["current_password"])
    ):
        request.user.set_password(form.cleaned_data["new_password"])
        request.user.save()
        login(request, request.user)
        return redirect("search")
    return render(request, "accounts/password.html", {"form": form})
