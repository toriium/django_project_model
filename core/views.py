from django.http import HttpRequest, JsonResponse
from django.contrib.auth.decorators import login_not_required

@login_not_required
async def health_check(request: HttpRequest):
    return JsonResponse({"status": "ok"})
