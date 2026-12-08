from django.shortcuts import render


async def test_websocket(request):
    return render(request, "library_app/test_websocket.html")
