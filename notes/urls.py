# notes/urls.py
from django.urls import path
from .views import (
    note_list,
    note_detail,
    note_create,
    note_update,
    note_delete,
    note_toggle_pinned,
)

urlpatterns = [
    # URL pattern for displaying a list of all notes.
    path("", note_list, name="note_list"),

    # URL pattern for displaying the details of a single note.
    path("notes/<int:pk>/", note_detail, name="note_detail"),

    # URL pattern for creating a new note.
    path("notes/new/", note_create, name="note_create"),

    # URL pattern for editing an existing note.
    path("notes/<int:pk>/edit/", note_update, name="note_update"),

    # URL pattern for deleting an existing note.
    path("notes/<int:pk>/delete/", note_delete, name="note_delete"),

    # URL pattern for toggling the pinned status of a note.
    path("notes/<int:pk>/toggle_pinned/", note_toggle_pinned,
         name="note_toggle_pinned"),
]
