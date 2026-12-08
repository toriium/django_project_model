from typing import Literal

from channels.generic.websocket import AsyncWebsocketConsumer
from pydantic import BaseModel, ValidationError
from core.utils import validate_model


class NumberRequestInput(BaseModel):
    value: float


class ResultResponse(BaseModel):
    type: Literal["result"] = "result"
    value: float


class ErrorResponse(BaseModel):
    type: Literal["error"] = "error"
    message: str


class TestWebSocketConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # HTTP middlewares (LoginRequiredMiddleware) don't run for websockets, so login is checked here
        if not self.scope["user"].is_authenticated:
            await self.close()
            return
        await self.accept()

    async def receive(self, text_data=None, bytes_data=None):
        msg = text_data

        request, error = validate_model(NumberRequestInput, {"value": msg})

        if error:
            response = ErrorResponse(message=error)
        else:
            response = ResultResponse(value=request.value * 2)
        await self.send(text_data=response.model_dump_json())
