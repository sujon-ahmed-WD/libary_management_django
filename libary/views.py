from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from libary.models import Book,Borrow_Record_Book
from libary.serializers import BookSerializers,BorrowBookSerializers,ReturnBookSerializers

# Create your views here.
class Book_View_set(ModelViewSet):
    queryset=Book.objects.all()
    serializer_class=BookSerializers
    
    
class BookBorrowView(ModelViewSet):
    queryset= Borrow_Record_Book.objects.all()
    serializer_class= BorrowBookSerializers  

class BookReturnView(ModelViewSet):
    queryset=Borrow_Record_Book.objects.all()
    serializer_class=ReturnBookSerializers