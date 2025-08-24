from rest_framework import serializers
from libary.models import Book,Borrow_Record_Book

class BookSerializers(serializers.ModelSerializer):
    author=serializers.CharField(read_only=True)
    class Meta:
        model= Book
        fields=['title','author','isbn','Book_pages','price']


class BorrowBookSerializers(serializers.ModelSerializer):
    book_name=serializers.CharField(source='book.title',read_only=True)
    member=serializers.CharField(source='member.name',read_only=True)
    class Meta:
        model=Borrow_Record_Book
        fields=['member','book_name','borrow_date','return_date']
        
class ReturnBookSerializers(serializers.ModelSerializer):
    book_name=serializers.CharField(source='book.title',read_only=True)
    member=serializers.CharField(source='member.name',read_only=True)
    class Meta:
        model=Borrow_Record_Book
        fields=['book_name','member','return_date']