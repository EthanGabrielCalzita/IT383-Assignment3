from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class User(AbstractUser):
    # Link to Department as required by the "Cost Center" upgrade
    department = models.ForeignKey(
        Department, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='users'
    )

class Asset(models.Model):
    name = models.CharField(max_length=200)
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    assigned_to = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='assets'
    )

    def __str__(self):
        return self.name

# PART 2: Relational Database Expansion
class MaintenanceLog(models.Model):
    # Linking to Asset with CASCADE as required
    asset = models.ForeignKey(
        Asset, 
        on_delete=models.CASCADE, 
        related_name='maintenance_logs'
    )
    # Required Fields: service_date, description, and cost
    service_date = models.DateField(default=timezone.now)
    description = models.TextField()
    cost = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Maintenance for {self.asset.name} on {self.service_date}"