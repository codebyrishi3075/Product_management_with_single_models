from django.db import models

class Product(models.Model):
    # id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)
    price = models.FloatField()
    description = models.TextField()
    # brand = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name