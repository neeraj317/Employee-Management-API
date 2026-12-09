<<<<<<< HEAD
=======

>>>>>>> dd335be (Updated Employee Management API project)
from rest_framework import serializers
from .models import Employee

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
<<<<<<< HEAD
        fields = '__all__'
=======
        fields = '__all__'
>>>>>>> dd335be (Updated Employee Management API project)
