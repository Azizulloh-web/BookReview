from django.urls import path
from .views import book_list, book_detail, create_book, edit_book, delete_book,download_book


urlpatterns = [
    path('', book_list),
    path('<int:book_id>/', book_detail),
    path('create/', create_book),
    path('edit/<int:book_id>/', edit_book),
    path('delete/<int:book_id>/', delete_book),
    path('download/<int:book_id>/', download_book, name='download_book'),
]
