from django.db import models


class Menu(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    menu_item_description = models.TextField(blank=True, default='')

    def __str__(self):
        return self.name


class Booking(models.Model):
    name = models.CharField(max_length=255)
    no_of_guests = models.IntegerField()
    booking_date = models.DateTimeField()

    def __str__(self):
        return f'{self.name} - {self.no_of_guests} guests on {self.booking_date}'
