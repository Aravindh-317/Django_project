from django.shortcuts import render

# Create your views here.
def home(request):
    content = {
        "Name": "Aravindh",
        "Age": 22,
        "City": "Chennai"
    }

    return render(request, 'home.html', content)

def add_product(request):
    return render(request, 'Addproduct.html')

def view_product(request):
    return render(request, 'viewProduct.html')