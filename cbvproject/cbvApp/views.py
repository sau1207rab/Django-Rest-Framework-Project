from django.shortcuts import render
from django.views import View
from django.http import HttpResponse
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from cbvApp.models import Book
from django.urls import reverse_lazy

#Class Based Views
class HelloWorld(View):
    def get(self, request):
        return HttpResponse('<h1>This response is from Class-Based View</h1>')

class TemplateCBV(TemplateView):
    template_name = 'cbvApp/results.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['name'] = 'Sunny'
        context['marks'] = 98
        context['subject'] = 'Python'
        return context

class BookListView(ListView):
    model = Book
    template_name = 'cbvApp/books.html'       # Optional (custom template)
    context_object_name = 'books'

class BookDetailView(DetailView):
    model = Book

class BookCreateView(CreateView):
    model = Book
    fields = '__all__'      # Required: defines fields shown in the form

class BookUpdateView(UpdateView):
    model = Book
    fields = ('pages', 'price')  # Specify editable fields

class BookDeleteView(DeleteView):
    model = Book
    success_url = reverse_lazy('list')