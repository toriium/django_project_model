from channels.generic.websocket import AsyncWebsocketConsumer


class TestWebSocketConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # HTTP middlewares (LoginRequiredMiddleware) don't run for websockets, so login is checked here
        if not self.scope["user"].is_authenticated:
            await self.close()
            return
        await self.accept()

    async def receive(self, text_data=None, bytes_data=None):
        # Sends the message back to the same connection
        await self.send(text_data=text_data)
