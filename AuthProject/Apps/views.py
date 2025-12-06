from django.shortcuts import render, redirect, HttpResponseRedirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from Apps.forms import SignUpForm

# Home Page
def home_page_view(request):
    return render(request, 'testapp/home.html')

# Login Required Pages
@login_required
def java_page_view(request):
    return render(request, 'testapp/javaexams.html')

@login_required
def python_page_view(request):
    return render(request, 'testapp/pythonexams.html')

@login_required
def aptitude_page_view(request):
    return render(request, 'testapp/aptitudeexams.html')

# Logout Page
def logout_view(request):
    return render(request, 'testapp/logout.html')

# Signup (User Registration)
def signup_view(request):
    form = SignUpForm()
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(user.password)  # 🔐 hash password
            user.save()
            return HttpResponseRedirect('/accounts/login/')
    return render(request, 'testapp/signup.html', {'form': form})
