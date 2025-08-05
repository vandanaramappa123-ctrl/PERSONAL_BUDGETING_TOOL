from django.db import models

class Income(models.Model):
    amount = models.FloatField()
    date = models.DateField()

class Expense(models.Model):
    amount = models.FloatField()
    date = models.DateField()
