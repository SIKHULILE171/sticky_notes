from django.shortcuts import render, get_object_or_404, redirect
from .models import Note
from .forms import NoteForm


def home(request):
    """
    Landing page view.

    Args:
        request (HttpRequest): The incoming HTTP request.

    Returns:
        HttpResponse: Rendered template showing the landing page.
    """
    return render(request, "home.html")


def note_list(request):
    """
    Display a list of all notes.

    Args:
        request (HttpRequest): The incoming HTTP request.

    Returns:
        HttpResponse: Rendered template showing all notes.
    """
    notes = Note.objects.all()
    return render(request, "notes/notes_list.html", {"notes": notes})


def note_detail(request, pk):
    """
    Display the details of a single note.

    Args:
        request (HttpRequest): The incoming HTTP request.
        pk (int): Primary key of the note to display.

    Returns:
        HttpResponse: Rendered template showing the note details.
    """
    note = get_object_or_404(Note, pk=pk)
    return render(request, "notes/notes_detail.html", {"note": note})


def note_create(request):
    """
    Create a new note.

    Args:
        request (HttpRequest): The incoming HTTP request.

    Returns:
        HttpResponse: Rendered template with the note form or
        redirect to the note list after creation.
    """
    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("note_list")
    else:
        form = NoteForm()
    return render(request, "notes/notes_form.html", {"form": form})


def note_update(request, pk):
    """
    Update an existing note.

    Args:
        request (HttpRequest): The incoming HTTP request.
        pk (int): Primary key of the note to update.

    Returns:
        HttpResponse: Rendered template with the note form or
        redirect to the note detail after update.
    """
    note = get_object_or_404(Note, pk=pk)
    if request.method == "POST":
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect("note_detail", pk=note.pk)
    else:
        form = NoteForm(instance=note)
    return render(request, "notes/notes_form.html", {"form": form})


def note_delete(request, pk):
    """
    Delete an existing note.

    Args:
        request (HttpRequest): The incoming HTTP request.
        pk (int): Primary key of the note to delete.

    Returns:
        HttpResponse: Rendered delete confirmation template or
        redirect to the note list after deletion.
    """
    note = get_object_or_404(Note, pk=pk)
    if request.method == "POST":
        note.delete()
        return redirect("note_list")
    return render(request, "notes/notes_confirm_delete.html", {"note": note})
