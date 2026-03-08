from django.test import TestCase
from django.urls import reverse
from .models import Note


class NoteModelTest(TestCase):
    def setUp(self):
        # Create a Note object for testing
        Note.objects.create(title="Test Note", content="This is a test note.")

    def test_note_has_title(self):
        # Test that a Note object has an expected title
        note = Note.objects.get(id=1)
        self.assertEqual(note.title, "Test Note")

    def test_note_has_content(self):
        # Test that a Note object has expected content
        note = Note.objects.get(id=1)
        self.assertEqual(note.content, "This is a test note.")


class NoteViewTest(TestCase):
    def setUp(self):
        # Create a Note object for testing views
        Note.objects.create(title="Test Note", content="This is a test note.")

    def test_note_list_view(self):
        # Test that the note list view returns a 200 status code
        response = self.client.get(reverse("note_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")

    def test_note_detail_view(self):
        # Test that the note detail view returns a 200 status code
        note = Note.objects.get(id=1)
        response = self.client.get(
            reverse("note_detail", kwargs={"pk": note.id})
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")
        self.assertContains(response, "This is a test note.")
