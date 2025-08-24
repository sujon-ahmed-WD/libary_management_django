from django.urls import path
from libary import views
urlpatterns = [
    path('',views.Book_View_set.as_view(),name='viewset'),
    path('',views.BookBorrowView.as_view(),name='brrowbook'),
    path('',views.BookReturnView.as_view(),name='return_book'),
]
