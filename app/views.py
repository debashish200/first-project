from django.shortcuts import render

# Create your views here.
def Deba(request):
    return render(request,'Deba.html')

def Emp(request):
    return render(request,'emp.html')

def Home(request):
    return render(request,'home.html')

def Calculator(request):
    return render(request,'calculator.html')