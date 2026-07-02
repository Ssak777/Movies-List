from django.db import models

# Create your models here.
class Movies(models.Model):
    moviename=models.CharField(max_length=30)
    genre=models.CharField(max_length=30)
    rating=models.DecimalField(max_digits=2,decimal_places=1)
    watched=models.CharField(max_length=30)
    description=models.TextField()
    photo=models.ImageField(upload_to='movies/', null=True)

    def __str__(self):
        return self.moviename