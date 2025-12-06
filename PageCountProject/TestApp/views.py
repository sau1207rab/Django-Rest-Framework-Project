from django.shortcuts import render
from TestApp.forms import LoginForm
# Create your views here.
#Cookies
def page_count_view(request):
    print('Cookies from the client:', request.COOKIES)
    count = int(request.COOKIES.get('count',0))
    count += 1
    response = render(request, 'TestApp/counter.html', {'count':count})
    response.set_cookie('count', count) # type: ignore
    return response

#Session
def home_view(request):
    form = LoginForm()
    return render(request, 'testapp/home.html', {'form':form})