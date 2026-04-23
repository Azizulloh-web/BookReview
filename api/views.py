from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from books.models import Book
from reviews.models import Review
from django.shortcuts import get_object_or_404
from .serializers import BookSerializer, ReviewSerializer

@api_view(['GET'])
def books_api(request):
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def book_detail_api(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    serializer = BookSerializer(book)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def add_review_api(request):
    book_id = request.data.get('book_id')
    rating = request.data.get('rating')
    comment = request.data.get('comment')

    if Review.objects.filter(user=request.user, book_id=book_id).exists():
        return Response({'error': 'Вы уже оставили отзыв'})
    review = Review.objects.create(
        user=request.user,
        book_id=book_id,
        rating=rating,
        comment=comment
    )

    serializer = ReviewSerializer(review)
    return Response(serializer.data)