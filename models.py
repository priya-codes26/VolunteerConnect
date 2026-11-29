from django.db import models

class Volunteer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    skills = models.CharField(max_length=200)

    def _str_(self):
        return self.name


class Shift(models.Model):
    shift_name = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    total_volunteers = models.IntegerField(default=10)

    def _str_(self):
        return self.shift_name