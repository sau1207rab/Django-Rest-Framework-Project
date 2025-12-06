from django.shortcuts import render
from TestApp.forms import StudentForm

def Student_view(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save(commit=True)
            return render(request, 'testapp/student.html', {
                'form': StudentForm(),  # Empty form after saving
                'message': 'Student registered successfully!'
            })
    else:
        form = StudentForm()  # For GET requests or invalid POST

    # ✅ Always return a response outside the if-else block
    return render(request, 'testapp/student.html', {'form': form})
