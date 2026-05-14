from django.shortcuts import render

# Create your views here.
def pooji(request):
    return render(request,'pooji.html')

def bhanu(request):
    return render(request,'bhanu.html')