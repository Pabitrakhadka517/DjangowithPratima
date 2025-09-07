from django.shortcuts import render, HttpResponse

# Create your views here.
def index(request):
    context={
        "variable1":" This is sent",
        "variable2":" Hey guys"
        
    }
    # return HttpResponse("This is Homepage")
    return render(request, "index.html", context)

def about(request):
    # return HttpResponse("This is About Page")
    return render(request, "about.html")

def services(request):
    # return HttpResponse("This is services Page")
    return render(request, "services.html")

def contact(request):
    # return HttpResponse("This is contact Page")
    return render(request, "contact.html")
