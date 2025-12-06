from django.shortcuts import render
import datetime
from django.http import HttpResponse

def display(request):
    return HttpResponse('<h1>Hello! Welcome To My First Application</h1>')

def time_info(request):
    date = datetime.datetime.now()
    print(type(date))
    msg = '<h1>Hello Friends, Good Evening!!!</h1><hr>'
    msg += '<h2>Now Server Time Is:'+str(date)+'</h2>'
    return HttpResponse(msg)

def get_greeting():
    current_hour = datetime.datetime.now().hour
    if 5 <= current_hour < 12:
        return '<h1>Hello, Good Morning!</h1>'
    elif 12 <= current_hour < 17:
        return '<h1>Hello, Good Afternoon!</h1>'
    elif 17 <= current_hour < 21:
        return '<h1>Hello, Good Evening!</h1>'
    else:
        return '<h1>Hello, Good Night!</h1>'

def greeting_view(request):
    greeting = get_greeting()  # Get the right greeting
    return HttpResponse(greeting)

def simpleInt(request):
    context = {}

    p = request.GET.get('p')
    t = request.GET.get('t')
    r = request.GET.get('r')

    if p and t and r:
        try:
            p = float(p)
            t = float(t)
            r = float(r)

            errors = []
            if p <= 0:
                errors.append(f"Principal amount {p} is invalid.")
            if t <= 0:
                errors.append(f"Time {t} is invalid.")
            if r <= 0:
                errors.append(f"Rate of interest {r} is invalid.")

            if errors:
                context['errors'] = errors
            else:
                si = (p * t * r) / 100
                total = p + si
                context.update({
                    'result': True,
                    'p': p,
                    't': t,
                    'r': r,
                    'si': si,
                    'total': total
                })
        except ValueError:
            context['errors'] = ['Invalid input. Please enter valid numbers.']

    return render(request, 'testapp/simple_interest.html', context)
