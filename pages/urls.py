from django.urls import path
from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("create/", views.create_note, name="create_note"),
    path("register/", views.register, name="register"),
    path("note/<int:note_id>/", views.view_note, name="view_note"),
    path("search/", views.search_notes, name="search_notes"),
    path("note/<int:note_id>/delete/", views.delete_note, name="delete_note"),
]
