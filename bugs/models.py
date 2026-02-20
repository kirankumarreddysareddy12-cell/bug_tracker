from django.db import models

class Bug(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    priority = models.CharField(max_length=50)
    assigned_to = models.CharField(max_length=100)
    status = models.CharField(max_length=50, default="Open")

    def __str__(self):
        return self.title