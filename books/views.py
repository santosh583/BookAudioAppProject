from django.shortcuts import render, get_object_or_404
from .models import Book
import pyttsx3

def book_list(request):
    books = Book.objects.all()
    return render(request, 'books/book_list.html', {'books': books})

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'books/book_detail.html', {'book': book})

def read_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    engine = pyttsx3.init()
    engine.say(book.description)
    engine.runAndWait()
    return render(request, 'books/book_detail.html', {'book': book, 'message': 'Reading started...'})
