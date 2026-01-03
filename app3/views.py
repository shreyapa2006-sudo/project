from django.shortcuts import render

# Create your views here.
def page1(request):
    return render(request ,'blog.html')
def page2(request):
    return render(request ,'port.html')
def page3(request):
    return render(request ,'to-do.html')