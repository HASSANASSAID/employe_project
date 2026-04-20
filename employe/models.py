from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    poste = models.CharField(max_length=50)
    salaire = models.DecimalField(max_digits=10 , decimal_places=2)

def __str__(self):
        return self.name