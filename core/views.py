from django.shortcuts import render

def index(request):
    return render(request, 'index.html')    

def portfolio(request):
    return render(request, 'portfolio.html')

def contato(request):
    return render(request, 'contato.html')