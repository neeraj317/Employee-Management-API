from django.db import models
<<<<<<< HEAD
=======
from datetime import date

class Employee(models.Model):
    # ... aapke purane fields (name, email, department, salary) waise hi rahenge
    designation = models.CharField(max_length=100, default="Employee")
    performance_score = models.PositiveSmallIntegerField(default=75)
    work_mode = models.CharField(max_length=10, default="Onsite")   # Onsite / Hybrid / Remote
    status = models.CharField(max_length=10, default="Active")      # Active / Resigned
    joined_date = models.DateField(default=date.today)
>>>>>>> dd335be (Updated Employee Management API project)

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
<<<<<<< HEAD
    salary = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name
=======
    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return self.name
>>>>>>> dd335be (Updated Employee Management API project)
