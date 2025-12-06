from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from Apps.models import Employee
from Apps.serializers import EmployeeSerializers
# Create your views here.
class EmployeeCRUDCBV(ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializers