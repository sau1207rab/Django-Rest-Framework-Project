from django.shortcuts import render
from TestApp.forms import studentForms
# Create your views here.
def student_input_view(request):
    submitted = False
    sname = ''
    if request.method == 'POST':
        form = studentForms(request.POST)
        if form.is_valid():
            print('Form Validation success and print data')
            print('Name:',form.cleaned_data['name'])
            print('RollNo:',form.cleaned_data['marks'])
            print('Marks:',form.cleaned_data['name'])
            sname = form.cleaned_data['name']
            submitted = True
    form = studentForms()
    return render(request,'testApp/input.html',{'form':form,'submitted':submitted,'sname':sname})