import math

from ninja import NinjaAPI, Schema
from ninja.security import django_auth

from library_app.models import Author
from django.db import models

api = NinjaAPI()


@api.get("/test-fetch/", auth=django_auth)
async def test_fetch(request):
    return {"text": "Text from API"}


class TextPayload(Schema):
    text: str


class TableSchema(Schema):
    limit: int
    offset: int
    qtd_pages: int
    columns: list[str]
    rows: list[dict]


async def build_model_response_table(table: type[models.Model], limit: int, offset: int, fields: list[str]) -> TableSchema:
    qtd_all_rows = await table.objects.acount()
    qtd_pages = math.ceil(qtd_all_rows / limit)

    # Fields that will be displayed in the table
    remove_fields = ["id", "created_at", "updated_at"]
    all_fields = [field.name for field in table._meta.fields]
    columns = fields if fields else all_fields
    columns = [column for column in columns if column not in remove_fields]

    rows = [row async for row in table.objects.all()[offset : offset + limit].values(*columns)]

    return TableSchema(
        limit=limit,
        offset=offset,
        qtd_pages=qtd_pages,
        columns=columns,
        rows=rows,
    )


@api.post("/test-post/", auth=django_auth)
async def test_post(request, payload: TextPayload):
    return {"text": payload.text}


@api.get("/authors", response=TableSchema)
async def list_authors(request, limit: int = 10, offset: int = 0):
    return await build_model_response_table(table=Author, limit=limit, offset=offset, fields=[])
