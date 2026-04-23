from django.urls import path
from .views import add_review, edit_review,delete_review

urlpatterns = [
    path('add/<int:book_id>/', add_review),
    path('edit/<int:review_id>/', edit_review, name='edit_r eview'),
    path('delete/<int:review_id>/', delete_review, name='delete_review'),
]
