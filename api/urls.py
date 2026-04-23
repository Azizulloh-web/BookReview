from django.urls import path
from .views import *

urlpatterns = [
    path('books/', books_api),
    path('books/<int:book_id>/', book_detail_api),
    path('reviews/add/', add_review_api),
]