<<<<<<< HEAD
from django.urls import path
from .views import (
    EmployeeListCreateView,
    EmployeeDetailView
)

urlpatterns = [
    path('', EmployeeListCreateView.as_view(), name='employee-list'),

    path('<int:pk>/', EmployeeDetailView.as_view(), name='employee-detail'),
]
=======

from django.urls import path
from .views import EmployeeListCreateView

urlpatterns = [
    path('', EmployeeListCreateView.as_view(), name='employee_list'),
]
>>>>>>> dd335be (Updated Employee Management API project)
