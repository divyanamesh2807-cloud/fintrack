from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone

KINDS = [("expense", "Expense"), ("income", "Income")]
CATEGORIES = [(c, c) for c in ("Salary", "Food", "Rent", "Travel", "Bills", "Shopping", "Health", "Education", "Other")]
positive = [MinValueValidator(0.01)]

class Transaction(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    kind = models.CharField("type", max_length=7, choices=KINDS, default="expense")
    category = models.CharField(max_length=20, choices=CATEGORIES)
    amount = models.DecimalField(max_digits=12, decimal_places=2, validators=positive)
    date = models.DateField(default=timezone.localdate)
    note = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ["-date", "-id"]

class Budget(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    category = models.CharField(max_length=20, choices=CATEGORIES)
    limit = models.DecimalField("monthly limit", max_digits=12, decimal_places=2, validators=positive)
