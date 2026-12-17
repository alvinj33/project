from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Author, ReadingListItem, Work


def home(request):
    authors = Author.objects.prefetch_related("works")
    if request.user.is_authenticated:
        saved_items = request.user.reading_list.select_related("work", "work__author")
        saved_work_ids = set(saved_items.values_list("work_id", flat=True))
    else:
        saved_items = []
        saved_work_ids = set()
    return render(request, "main/mysite.html", {
        "authors": authors,
        "saved_items": saved_items,
        "saved_work_ids": saved_work_ids,
    })


def sources(request):
    authors = Author.objects.prefetch_related("works")
    return render(request, "main/sources.html", {"authors": authors})


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})


@login_required
@require_POST
def toggle_work(request, work_id):
    work = get_object_or_404(Work, pk=work_id)
    item, created = ReadingListItem.objects.get_or_create(user=request.user, work=work)
    if not created:
        item.delete()
    return redirect("home")
