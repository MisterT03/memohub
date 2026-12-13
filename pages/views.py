import logging

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.db import connection

from .models import Note
from .forms import NoteForm, RegisterForm


logger = logging.getLogger("django")


@login_required
def home(request):
    notes = Note.objects.filter(owner=request.user)
    return render(request, "pages/home.html", {"notes": notes})


@login_required
def create_note(request):
    if request.method == "POST":
        form = NoteForm(request.POST)

        if form.is_valid():
            note = form.save(commit=False)
            note.owner = request.user
            note.save()
            return redirect("home")
    else:
        form = NoteForm()

    return render(request, "pages/create_note.html", {"form": form})


@login_required
def delete_note(request, note_id):
    if request.method == "POST":
        note = get_object_or_404(
            Note,
            id=note_id,
            owner=request.user
        )
        note.delete()

    return redirect("home")


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = RegisterForm()

    return render(request, "pages/register.html", {"form": form})


def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            return redirect("home")

        # VULNERABLE:
        # Failed login attempts are not logged.

        # FIX:
        #logger.warning(
            #"Failed login for username=%s from IP=%s",
            #request.POST.get("username"),
            #request.META.get("REMOTE_ADDR")
        #)
    else:
        form = AuthenticationForm(request)

    return render(request, "registration/login.html", {"form": form})


@login_required
def view_note(request, note_id):
    # VULNERABLE:
    note = Note.objects.get(id=note_id)

    # FIX:
    # note = get_object_or_404(
    #     Note,
    #     id=note_id,
    #     owner=request.user
    # )

    return render(request, "pages/view_note.html", {"note": note})


@login_required
def search_notes(request):
    query = request.GET.get("q", "")

    with connection.cursor() as cursor:
        # VULNERABLE:
        sql = (
            "SELECT id, title, content FROM pages_note "
            "WHERE owner_id = " + str(request.user.id) +
            " AND title LIKE '%" + query + "%'"
        )
        cursor.execute(sql)

        # FIX:
        # sql = (
        #     "SELECT id, title, content FROM pages_note "
        #     "WHERE owner_id = %s AND title LIKE %s"
        # )
        # cursor.execute(sql, [request.user.id, "%" + query + "%"])

        notes = cursor.fetchall()

    return render(request, "pages/search.html", {"notes": notes})