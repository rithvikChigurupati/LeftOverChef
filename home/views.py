from django.shortcuts import render, redirect

def landing_view(request):
    # Redirect to profile if user is already authenticated
    if request.user.is_authenticated:
        return redirect('auth:profile')
    return render(request, 'home/landing.html')
