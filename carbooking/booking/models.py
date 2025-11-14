from django.db import models

class CarBooking(models.Model):
    name = models.CharField(max_length=100)               # required
    email = models.EmailField()                           # required
    pickup_date = models.DateField()                      # required
    return_date = models.DateField()                      # required
    car_name = models.CharField(max_length=100)           # required

    def __str__(self):
        return f"{self.name} - {self.car_name}"

