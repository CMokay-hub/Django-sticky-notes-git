# notes/forms.py
from django import forms
from .models import Note


class NoteForm(forms.ModelForm):
    """Form for creating and updating notes.

    Fields:
        title: CharField - A title of the note.
        content: TextField - The main content of the note.
        color: CharField - A colour to display the note.
        pinned: BooleanField - Whether the note is pinned to the top.

        Meta class:
            - Defines the model to use (Note) and the fields to
              include in the form.

    :param forms.ModelForm: Django's base form class for creating forms from
        models.
    """

    class Meta:
        model = Note
        fields = ["title", "content", "color", "pinned"]
