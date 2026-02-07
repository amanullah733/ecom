from django.shortcuts import render

# Create your views here.
def fashion_home(request):
    return render(request,'fashion.html',{'fashion':True})

def mens(request):
    return render(request,'mens.html',{'fashion':True})

def women(request):
    return render(request,'women.html',{'fashion':True})

def kids(request):
    return render(request,'kids.html',{'fashion':True})