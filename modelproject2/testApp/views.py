from django.shortcuts import render
from testApp.models import Employee
# Create your views here.
def emp_data_view(request):
    emp_list = Employee.objects.all()
    my_dict = {'emp_list': emp_list}
    return render(request, 'testApp/emp.html',my_dict)
