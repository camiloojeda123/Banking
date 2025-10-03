from django.db import models

class Country(models.Model):
    name = models.CharField(max_length=100)
    abbrev = models.CharField(max_length=10)
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.name
