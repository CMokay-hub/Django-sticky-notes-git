# notes/models.py
from django.db import models


class Note(models.Model):
    """Model representing a sticky note.

    Fields:
       user: ForeignKey - The user who owns the note.
        title: CharField - A title of the note.
        content: TextField - The main content of the note.
        color: CharField - A colour to display the note.
        pinned: BooleanField - Whether the note is pinned to the top.
        created_at: DateTimeField - Set to the current date and time
        when the note is created.

    Relationships:
        author: ForeignKey to User - The user who created the note

    Methods:
        __str__: Returns a string representation of the note, including
        the title.

    :param models.Model: Django's base model class.
    """
    user = models.ForeignKey(
        "Author", on_delete=models.CASCADE, null=True, blank=True
        )
    title = models.CharField(max_length=255)
    content = models.TextField()
    color = models.CharField(max_length=20, default="yellow")
    pinned = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Author(models.Model):
    """Model representing an author of a note.

    Fields:
        name: CharField - The name of the author.

    Methods:
        __str__: Returns a string representation of the author, including
        the name.

    :param models.Model: Django's base model class.
    """
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
