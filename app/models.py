from django.db import models

class Gender(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
    
class Film(models.Model):
    name = models.CharField(max_length=100)
    director = models.CharField(max_length=120)
    created_at = models.DateField()
    gender = models.ForeignKey(Gender, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class Client(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    born_date = models.DateField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.full_name

