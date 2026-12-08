from django.urls import path

from .consumers import TestWebSocketConsumer

websocket_urlpatterns = [
    path("ws/test/", TestWebSocketConsumer.as_asgi()),
]
