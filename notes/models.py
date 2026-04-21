from django.db import models


class Note(models.Model):
    """
    Model representing a sticky note.

    Fields:
        title (CharField): The title of the note.
        content (TextField): The body text of the note.
        created_at (DateTimeField): The date and time when the note was created.
    """

    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """
        Return the note title as its string representation.

        Returns:
            str: The title of the note.
        """
        return self.title
