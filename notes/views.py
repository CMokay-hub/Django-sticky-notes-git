# notes/views.py
from django.shortcuts import get_object_or_404, redirect, render
from .models import Note
from .forms import NoteForm


def note_list(request):
    """
    View to display a list of all notes.

    :param request: The HTTP request object.
    :return: A rendered template with the list of notes.
    """
    notes = Note.objects.all()

    # Creating a context dictionary to pass data
    context = {"notes": notes,
               "page_title": "All Notes"}

    return render(request, "notes/note_list.html", context)


def note_toggle_pinned(request, pk):
    """
    View to toggle the pinned status of a note.

    :param request: The HTTP request object.
    :param pk: The primary key of the note to toggle.
    :return: A redirect to the note list after toggling the pinned status.
    """
    note = get_object_or_404(Note, pk=pk)
    note.pinned = not note.pinned
    note.save()
    return redirect("note_list")


def note_detail(request, pk):
    """
    View to display the details of a single note.

    :param request: The HTTP request object.
    :param pk: The primary key of the note to display.
    :return: A rendered template with the note details.
    """
    note = get_object_or_404(Note, pk=pk)

    return render(request, "notes/note_detail.html", {"note": note})


def note_create(request):
    """
    View to create a new note.

    :param request: The HTTP request object.
    :return: A rendered template with the note creation form or a redirect
             to the note list on successful creation.
    """
    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.owner = request.user
            note.save()
            return redirect("note_list")
    else:
        form = NoteForm()

    return render(request, "notes/note_form.html", {"form": form})


def note_update(request, pk):
    """
    View to update an existing note.

    :param request: The HTTP request object.
    :param pk: The primary key of the note to update.
    :return: A rendered template with the note update form or a redirect
             to the note detail on successful update.
    """
    note = get_object_or_404(Note, pk=pk)

    if request.method == "POST":
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            note = form.save(commit=False)
            note.owner = request.user
            note.save()
            return redirect("note_list")
    else:
        form = NoteForm(instance=note)

    return render(request, "notes/note_form.html", {"form": form})


def note_delete(request, pk):
    """
    View to delete an existing note.

    :param request: The HTTP request object.
    :param pk: The primary key of the note to delete.
    :return: A rendered template with the note deletion confirmation or a
             redirect to the note list on successful deletion.
    """
    note = get_object_or_404(Note, pk=pk)
    note.delete()
    return redirect("note_list")
