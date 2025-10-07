from django.db import models

class authorModel(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    biography = models.TextField(blank=True, null=True)
    created_at = models.DateField(auto_now_add=True)
    author_image=models.ImageField(null=True,upload_to="media/book_picture")

    def __str__(self):
        return self.name


class categoryModel(models.Model):
    name = models.CharField(max_length=100, unique=True,null=True)

    def __str__(self):
        return self.name

class bookModel(models.Model):
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    author = models.ForeignKey(authorModel, on_delete=models.CASCADE,null=True) 
    categories = models.ForeignKey(categoryModel, on_delete=models.CASCADE,null=True) 
    isbn = models.CharField(max_length=20, unique=True , null=True)
    published_date = models.DateField()
    total_pages = models.IntegerField()
    price = models.DecimalField(max_digits=8, decimal_places=2 ,null=True)
    created_at = models.DateField(auto_now_add=True)
    book_image=models.ImageField(null=True, upload_to="media/book_picture")

    def __str__(self):
        return self.title
