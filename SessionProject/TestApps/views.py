from django.shortcuts import render
import datetime
# Create your views here.
def home_view(request):
    return render(request, 'testapp/home.html')
#Age
def age_view(request):
    username = request.GET['name']
    response = render(request, 'testapp/age.html', {'name':username})
    response.set_cookie('name', username)
    return response
#GF
def gf_view(request):
    username = request.COOKIES.get('name')
    age = request.GET['age']
    response = render(request, 'testapp/gf.html', {'name': username})
    response.set_cookie('age', age)
    return response

#result
def results_view(request):
    username = request.COOKIES.get('name')
    age = request.COOKIES.get('age')
    gf = request.GET.get['gf']
    date_time = datetime.datetime.now()
    context = {
        'name': username,
        'age': age,
        'gf':gf,
        'date_time': date_time
    }

    return render(request, 'testapp/results.html', context)

#Datetime
def date_time(request):
    name = request.GET['name']
    response = render(request, 'testapp/datetime.html',{'name':name})
    response.set_cookie('name',name)
    return response