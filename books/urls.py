from django.urls import path
from .views import (
    register_user,
    LogoutView,
    BookListCreateView,
    BookDetailView
)

urlpatterns = [
    path('register/', register_user, name='register'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('books/', BookListCreateView.as_view(), name='book-list-create'),
    path('books/<int:pk>/', BookDetailView.as_view(), name='book-detail'),
]