from django.shortcuts import render

# create your views here.
def homepage(request):
    return render(request,"home.html", {})
def aboutpage(request):
    return render(request,"about.html", {})
def contextpage(request):
    return render(request,"context.html", {})
def servicespage(request):
    return render(request,"services.html", {})