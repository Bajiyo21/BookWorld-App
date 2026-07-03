from django.db import models
from django.contrib.auth.models import User
GENRE_CHOICES = [
        ('Fantasy', 'Fantasy'),
        ('Science Fiction', 'Science Fiction'),
        ('Mystery', 'Mystery'),
        ('Romance', 'Romance'),
        ('Thriller', 'Thriller'),
        ('Horror', 'Horror'),
        ('Biography', 'Biography'),
        ('History', 'History'),
        ('Self Help', 'Self Help'),
        ('Technology', 'Technology'),
        ('Education', 'Education'),
        ('Comics', 'Comics'),
        ('Children', 'Children'),
        ('Poetry', 'Poetry'),
        
    ]



class Book(models.Model):
    owner=models.ForeignKey(User,on_delete=models.CASCADE,related_name='books', null=True, blank=True)
    title=models.CharField(max_length=100)
    author=models.CharField(max_length=100)
    price=models.IntegerField()
    image=models.ImageField(upload_to="books/",null=True, blank=True)
    imageurl=models.URLField(null=True,blank=True)
    genre = models.CharField(
      max_length=30,
      choices=GENRE_CHOICES,
      default='Other') 
    def __str__(self):
      return self.title
# Create your models here.
