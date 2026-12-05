from django.contrib import messages
from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .forms import GuestbookEntryForm
from .models import GuestbookEntry
from .posts import POSTS


def home(request):
    return render(request, "blog/home.html", {"posts": POSTS})


def about(request):
    return render(request, "blog/about.html")


def post_detail(request, slug):
    if slug not in POSTS:
        raise Http404("Пост не найден")
    return render(request, "blog/post_detail.html", {"post": POSTS[slug]})


@require_http_methods(["GET", "HEAD", "POST"])
def guestbook(request):
    form = GuestbookEntryForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Спасибо! Ваш отзыв отправлен на проверку.")
        return redirect("blog:guestbook")

    entries = GuestbookEntry.objects.filter(approved=True)
    return render(request, "blog/guestbook.html", {"form": form, "entries": entries})

