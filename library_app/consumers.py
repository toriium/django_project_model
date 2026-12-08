from typing import Literal

from channels.generic.websocket import AsyncJsonWebsocketConsumer
from pydantic import BaseModel, Field

from core.utils import validate_model


class NumberRequestInput(BaseModel):
    value: float = Field(allow_inf_nan=False)

class ResultResponse(BaseModel):
    type: Literal["result"] = "result"
    value: float


class ErrorResponse(BaseModel):
    type: Literal["error"] = "error"
    message: str


class TestWebSocketConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        # HTTP middlewares (LoginRequiredMiddleware) don't run for websockets, so login is checked here
        if not self.scope["user"].is_authenticated:
            await self.close()
            return
        await self.accept()

    async def receive(self, text_data=None, bytes_data=None, **kwargs):
        # The base class runs json.loads here and drops the connection on invalid JSON; reply with an error instead
        # ValueError covers both json.JSONDecodeError and the base class's "No text section" (empty message)
        try:
            await super().receive(text_data, bytes_data, **kwargs)
        except ValueError:
            await self.send_json(ErrorResponse(message="Invalid JSON").model_dump())

    async def receive_json(self, content, **kwargs):
        # content is already a dict (or list, number...) decoded from the JSON text
        request, error = validate_model(NumberRequestInput, content)

        if error:
            response = ErrorResponse(message=error)
        else:
            response = ResultResponse(value=request.value * 2)
        await self.send_json(response.model_dump())
