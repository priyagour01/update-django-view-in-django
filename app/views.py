from django.shortcuts import render

# Create your views here.

# View एक Python function (ya class) hota hai jo request ko receive karta hai 
# aur response return karta hai.

# Template : A Template is an HTML file that displays data to the user.
# It uses Django Template Language (DTL) to show dynamic data.

def home(req):
    return render(req, 'home.html', {"name":"Priya Gour"})