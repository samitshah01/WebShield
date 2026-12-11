from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.db import connection
from django.shortcuts import get_object_or_404, redirect, render
from .models import Comment, Post
from .forms import SearchForm


def search(request):
    q = request.GET.get("q", "")
    form = SearchForm(request.GET or None)
    if not settings.BASELINE and not form.is_valid():
        q = ""
    if settings.BASELINE:
        with connection.cursor() as c:
            c.execute(
                f"SELECT id FROM posts_post WHERE title LIKE '%{q}%' OR body LIKE '%{q}%'"
            )
            ids = [r[0] for r in c.fetchall()]
        posts = Post.objects.filter(id__in=ids)
    else:
        posts = Post.objects.filter(title__icontains=q) | Post.objects.filter(
            body__icontains=q
        )
    return render(
        request,
        "posts/search.html",
        {"posts": posts, "query": q, "baseline": settings.BASELINE, "form": form},
    )


@login_required
def detail(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    if request.method == "POST" and request.POST.get("body"):
        Comment.objects.create(
            post=post, author=request.user, body=request.POST["body"]
        )
        return redirect("detail", post_id=post.id)
    return render(
        request,
        "posts/detail.html",
        {
            "post": post,
            "comments": post.comments.select_related("author"),
            "baseline": settings.BASELINE,
        },
    )
