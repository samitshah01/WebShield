from django.conf import settings
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404, redirect, render
from posts.models import Comment

User = get_user_model()


def _denied(request):
    return not request.user.is_authenticated or not request.user.is_staff


def index(request):
    if not settings.BASELINE and _denied(request):
        from django.http import HttpResponseForbidden

        return HttpResponseForbidden("Forbidden")
    return render(
        request,
        "adminpanel/index.html",
        {
            "users": User.objects.all(),
            "comments": Comment.objects.select_related("author", "post"),
        },
    )


def delete_comment(request, comment_id):
    if not settings.BASELINE and _denied(request):
        from django.http import HttpResponseForbidden

        return HttpResponseForbidden("Forbidden")
    get_object_or_404(Comment, pk=comment_id).delete()
    return redirect("admin_index")
