import math

from channels.generic.websocket import AsyncWebsocketConsumer


def parse_number(text: str) -> int | float | None:
    """Returns the text as int or float, or None if it isn't a finite number."""
    text = text.strip()
    try:
        return int(text)
    except ValueError:
        pass
    try:
        number = float(text)
    except ValueError:
        return None
    # float() also accepts "nan" and "inf"
    return number if math.isfinite(number) else None


class TestWebSocketConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # HTTP middlewares (LoginRequiredMiddleware) don't run for websockets, so login is checked here
        if not self.scope["user"].is_authenticated:
            await self.close()
            return
        await self.accept()

    async def receive(self, text_data=None, bytes_data=None):
        number = parse_number(text_data or "")
        if number is None:
            await self.send(text_data=f"Error: '{text_data}' is not a number")
            return
        await self.send(text_data=str(number * 2))
