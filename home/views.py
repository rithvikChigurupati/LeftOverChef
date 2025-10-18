from django.shortcuts import render, redirect

def landing_view(request):
    return render(request, 'home/landing.html')
