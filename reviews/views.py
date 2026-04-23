from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Review
from books.models import Book
from django.contrib import messages
from .forms import ReviewForm

@login_required
def add_review(request, book_id):
    if request.method == 'POST':

        if Review.objects.filter(user=request.user, book_id=book_id).exists():
            messages.error(request, "Ты уже оставил отзыв")
            return redirect(f'/books/{book_id}/')

        book = Book.objects.get(id=book_id)
        rating = request.POST['rating']
        comment = request.POST['comment']

        Review.objects.create(
            user=request.user,
            book=book,
            rating=rating,
            comment=comment
        )

        messages.success(request, "Отзыв добавлен!")

    return redirect(f'/books/{book_id}/')

@login_required
def edit_review(request, review_id):
    review = get_object_or_404(Review, id=review_id)

    # ❗ защита — только автор
    if review.user != request.user:
        return redirect('/books/')

    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            return redirect(f'/books/{review.book.id}/')
    else:
        form = ReviewForm(instance=review)

    return render(request, 'reviews/edit_review.html', {'form': form})

@login_required
def delete_review(request, review_id):
    review = get_object_or_404(Review, id=review_id)

    # ❗ защита — только автор
    if review.user != request.user:
        return redirect('/books/')

    if request.method == 'POST':
        book_id = review.book.id
        review.delete()
        return redirect(f'/books/{book_id}/')

    return render(request, 'reviews/delete_review.html', {'review': review})




