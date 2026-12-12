from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from library_app.api import api
from core import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api.urls),
    path("health_check/", views.health_check, name="health_check"),
    path("", include("django.contrib.auth.urls")),
    path("", include("library_app.urls")),
]

# Serves uploads in local dev (`mise run local`, no Caddy); no-op when DEBUG is False, where Caddy serves /media/
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
