from django.shortcuts import render


async def home(request):
    return render(request, "library_app/home.html")
