from django.db import models
from category.models import Category

class Product(models.Model):
    category = models.ForeignKey(
        Category,
        related_name="products",
        on_delete=models.CASCADE
    )
    name = models.CharField(max_length=200)
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )
    image = models.ImageField(upload_to="products/", blank=True, null=True)

    def __str__(self):
        return self.name
