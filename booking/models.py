from django.contrib.auth.models import User
from django.db import models

class Table(models.Model):
    number = models.IntegerField(unique=True)
    image = models.ImageField(upload_to='tables/')
    seats = models.IntegerField(default=1)

    def __str__(self):
        return f"Столик {self.number} - {self.seats} мест(-а)"

class Reservation(models.Model):
    table = models.ForeignKey(Table, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    hour_start = models.IntegerField()
    hour_end = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'БРОНЬ: Столик #{self.table.number} на {self.date} ({self.hour_start} - {self.hour_end})'