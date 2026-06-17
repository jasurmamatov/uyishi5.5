from django.db import models

# Create your models here.
from django.db import models



class About(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='about/',default='/default_3.jpg')

    opened_year = models.PositiveIntegerField()
    clients_count = models.PositiveIntegerField()
    event_count = models.PositiveIntegerField()
    awards_count = models.PositiveIntegerField()

    def __str__(self):
        return self.title






class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name