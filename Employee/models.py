from django.db import models
from django.db import models
class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=50)
    designation = models.CharField(max_length=50)
    salary = models.IntegerField()

    def __str__(self):
        return self.name

# Create your models here.
