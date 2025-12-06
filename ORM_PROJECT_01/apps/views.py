from django.shortcuts import render
from apps.models import Employee

def retrieve_view(request):
    emp_list = Employee.objects.all()
    return render(request, 'apps/index.html', {'emp_list': emp_list})