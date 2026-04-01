from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def posts_list_news(request):
    return render(request, 'catalog.html')

def posts_details(request, id):
    return HttpResponse('User')

