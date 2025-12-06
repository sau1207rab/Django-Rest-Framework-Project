from django.shortcuts import render, redirect, get_object_or_404
from apps.models import Employee
from apps.forms import EmployeeForm
# Retrieve all employees.
def retrieve_view(request):
    emp_list = Employee.objects.all()
    return render(request, 'testapp/index.html',{'emp_list':emp_list})

# Insert new employee
def insert_view(request):
    form = EmployeeForm()
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    return render(request, 'testapp/insert.html', {'form':form})

# update existing employee
def update_view(request, id):
    emp = get_object_or_404(Employee, id=id)
    form = EmployeeForm(instance=emp)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=emp)
        if form.is_valid():
            form.save()
            return redirect('/')
    return render(request, 'testapp/update.html', {'form':form})

# Delete employee
def delete_view(request, id):
    emp = get_object_or_404(Employee, id=id)
    if request.method == 'POST':
        emp.delete()
        return redirect('/')
    return render(request, 'testapp/delete.hmtl', {'emp': emp})