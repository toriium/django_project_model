from django.shortcuts import render


async def test_post(request):
    return render(request, "library_app/test_post.html")
