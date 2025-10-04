from django.db import models

# Create your models here.
class Category(models.Model):
    title = models.CharField(max_length=255,unique=True)
    imageUrl = models.URLField(blank=True)
    def __str__(self):
        return self.title   

class Brand(models.Model):
    title = models.CharField(max_length=255,unique=True)
    imageUrl = models.URLField(blank=True)
    def __str__(self):
        return self.title 

class Product(models.Model):
    title = models.CharField(max_length=255,unique=True)
    price = models.FloatField(default=0,blank=False)
    description = models.TextField(max_length=550)
    isFeatured = models.BooleanField(default=True)
    
    def __str__(self):
        return self.title 