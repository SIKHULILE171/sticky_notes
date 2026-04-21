from django import forms
from .models import Note


class NoteForm(forms.ModelForm):
    """
    Form for creating and editing notes.

    This form is based on the Note model and includes
    fields for the note title and content.
    """

    class Meta:
        """
        Meta configuration for NoteForm.

        Attributes:
            model (Note): The model that this form is built from.
            fields (list): The fields to include in the form.
        """

        model = Note
        fields = ["title", "content"]
