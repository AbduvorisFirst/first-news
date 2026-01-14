from django.db import models



class Category(models.Model):
    name = models.CharField(max_length=56)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField()
    ctg = models.ForeignKey(Category, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='images', null=True, blank=True)

    is_Product = models.PositiveIntegerField()
    is_there = models.BooleanField(default=True)
    time = models.TimeField(auto_now=True)

    def __str__(self):
        return self.name

class Client(models.Model):
    name = models.CharField(max_length=56)
    product = models.CharField(max_length=56)

    def __str__(self):
        return self.name

class Popular(models.Model):
    name = models.CharField(max_length=56)
    how_many = models.PositiveIntegerField()

    def __str__(self):
        return self.name