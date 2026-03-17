from django.core.validators import MinValueValidator
from django.db import models


class Menu(models.Model):
    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    inventory = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0, message='Cannot be negative')],
    )

    def __str__(self):
        return self.title
    


class Booking(models.Model):
    name = models.CharField(max_length=255)
    no_of_guests = models.IntegerField()
    booking_date = models.DateTimeField()

    def __str__(self):
        return f"{self.name} - {self.no_of_guests} guests"
