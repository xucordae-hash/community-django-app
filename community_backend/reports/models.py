from django.db import models

class Report(models.Model):
    TYPE_CHOICES = [
        ('Electricity', 'Electricity'),
        ('Water', 'Water'),
        ('Road', 'Road'),
        ('Other', 'Other'),
    ]

    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=255)
    status = models.CharField(max_length=20, default="Submitted")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.type