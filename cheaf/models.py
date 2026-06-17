from django.db import models
from django.db import models
# Create your models here.
class Chef(models.Model):
    name = models.CharField(max_length=100)
    profession = models.CharField(max_length=100)
    image = models.ImageField(upload_to='chef/',default='/default.jpg')
    facebook = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    pin = models.BooleanField(default=False)

    def __str__(self):
        return self.name
