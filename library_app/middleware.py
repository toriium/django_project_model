from asgiref.sync import markcoroutinefunction
from django.core.exceptions import PermissionDenied

ALLOWED_PATHS_FOR_USER = ("/", "/authors/", "/api/authors")


class RestrictNonAuthorizedUserMiddleware:
    sync_capable = False
    async_capable = True

    def __init__(self, get_response):
        self.get_response = get_response
        markcoroutinefunction(self)

    async def __call__(self, request):
        user = await request.auser()
        if user.is_authenticated and user.username == "non_authorized_user":
            if request.path not in ALLOWED_PATHS_FOR_USER:
                raise PermissionDenied("User can't access this page.")
        return await self.get_response(request)
