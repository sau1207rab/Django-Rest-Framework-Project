from django.shortcuts import render

# Create your views here.
def base_view(request):
    return render(request,'AdvTempApp/base.html')
def movie_view(request):
    return render(request,'AdvTempApp/movie.html')
def sports_view(request):
    return render(request,'AdvTempApp/sports.html')
def politics_view(request):
    return render(request,'AdvTempApp/politics.html')