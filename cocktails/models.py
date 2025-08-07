from django.db import models

# Create your models here.

class SearchCount(models.Model):
    drink_name=models.CharField(max_length=100,unique=True)
    search_count=models.PositiveIntegerField(default=0)


    def __str__(self):
        return f"{self.drink_name}--{self.search_count}"

