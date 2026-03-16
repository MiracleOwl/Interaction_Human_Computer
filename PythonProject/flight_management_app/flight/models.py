from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User


class Cuisine(models.Model):
    name = models.CharField(max_length=100)
    country_of_origin = models.CharField(max_length=100)
    description = models.TextField()
    trending = models.BooleanField(default=False)

def __str__(self):
    return self.name


class Restaurant(models.Model):
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=200)
    description = models.TextField()
    cuisine = models.ForeignKey(Cuisine, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='restaurants/')
    max_capacity = models.IntegerField()

def __str__(self):
    return self.name


class Reservation(models.Model):

    STATUS_CHOICES = [
    ('confirmed', 'Потврдена'),
    ('pending', 'Во чекање'),
    ('cancelled', 'Откажана')
    ]

    date_time = models.DateTimeField()
    number_of_guests = models.IntegerField()
    special_requests = models.TextField(blank=True)
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    estimated_price = models.DecimalField(max_digits=8, decimal_places=2)

def __str__(self):
    return f"{self.restaurant} - {self.date_time}"