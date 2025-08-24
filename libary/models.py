from django.db import models

# Create your models here.

class Author(models.Model):
    name=models.CharField(max_length=100)
    biography=models.TextField(blank=True,null=True)
    
    def __str__(self):
        return self.name
       
class Book(models.Model):
    title=models.CharField(max_length=100)
    author=models.ForeignKey(Author,on_delete=models.CASCADE,related_name='books')
    isbn=models.CharField(unique=True, max_length=100)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    Book_pages=models.DecimalField(max_digits=10,decimal_places=2)
    def __str__(self):
        return self.title

class Member(models.Model):
    name=models.CharField(max_length=10,blank=True,null=True)
    email=models.EmailField(unique=True)
    
    def __str__(self):
        return self.name if self.name else self.email

class Borrow_Record_Book(models.Model):
     book=models.ForeignKey(Book,on_delete=models.CASCADE,related_name='borrow_records')
     member=models.ForeignKey(Member,on_delete=models.CASCADE,related_name='borrowed_books')
     borrow_date=models.DateField(auto_now_add=True)
     return_date=models.DateField(blank=True,null=True)
     
     def __str__(self):
        
        return f"{self.member_name} borrowed {self.book_title}"
    
    