from django.db import models

class Portfolio(models.Model):
    image = models.ImageField()
    title = models.CharField()
    link = models.CharField()

    def __str__(self):
        return self.title

class Comment(models.Model):
    image = models.ImageField()
    about = models.CharField()
    name = models.CharField()

    def __str__(self):
        return self.name



class Service(models.Model):
    name = models.CharField()
    description = models.TextField()

class Contact(models.Model):
    name = models.CharField()
    email = models.EmailField()
    message = models.TextField()