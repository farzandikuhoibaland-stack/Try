from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length = 255)

    def __str__(self):
        return f'{self.name}'



class Expense(models.Model):
    name = models.CharField(max_length = 255)
    category = models.ForeignKey(Category, on_delete = models.CASCADE)
    amount = models.DecimalField(max_digits = 10, decimal_places = 2)
    date = models.DateField()
    comment = models.CharField(max_length = 255, blank = True)


    def __str__(self):
        return f'{self.name}'