from django.shortcuts import render, get_object_or_404, redirect
from .models import Book
from django.db.models import Q
from django.db.models import Avg
from .forms import BookForm
from django.contrib import messages
from django.http import FileResponse
from django.contrib.auth.decorators import login_required


@login_required
def download_book(request, book_id):
    book = Book.objects.get(id=book_id)
    return FileResponse(book.file.open(), as_attachment=True)

@login_required
def book_list(request):
    query = request.GET.get('q', '').strip()

    books = Book.objects.all()

    if len(query) >= 1:  # 👈 теперь даже 1 буква работает
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query)
        )
    books = books.annotate(avg_rating=Avg("reviews__rating"))
    return render(request, 'books/book_list.html', {
        'books': books,
        'query': query
    })



@login_required
def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    reviews = book.reviews.all()
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg']

    return render(request, 'books/book_detail.html', {
        'book': book,
        'reviews': reviews,
        'avg_rating': avg_rating
    })

@login_required
def create_book(request):
    if not request.user.is_staff:
        return redirect('/books/')

    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, "Книга добавлена!")
            return redirect('/books/')
    else:
        form = BookForm()

    return render(request, 'books/book_create.html', {'form': form})

@login_required
def edit_book(request, book_id):
    if not request.user.is_staff:
        return redirect('/books/')

    book = get_object_or_404(Book, id=book_id)

    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)

        if form.is_valid():
            form.save()
            return redirect(f'/books/{book.id}/')
    else:
        form = BookForm(instance=book)

    return render(request, 'books/edit_book.html', {'form': form})

@login_required
def delete_book(request, book_id):
    if not request.user.is_staff:
        return redirect('/books/')

    book = get_object_or_404(Book, id=book_id)

    if request.method == 'POST':
        book.delete()
        return redirect('/books/')

    return render(request, 'books/delete_confirm.html', {'book': book})
