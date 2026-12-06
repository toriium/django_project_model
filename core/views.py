from django.http import HttpRequest, JsonResponse


async def health_check(request: HttpRequest):
    return JsonResponse({"status": "ok"})
