from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
# def index(request):
#     context = {
#         'name': 'Patrick',
#         'age': 30,
#         'location': 'New York',
#     }
#     return render(request, 'index.html', context)
def index(request):
    return render(request, 'index.html')
def counter(request):
    message = request.POST['message']
    amount_of_words = len(message.split())
    return render(request, 'counter.html', { 'amount': amount_of_words})