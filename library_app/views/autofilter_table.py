from django.shortcuts import render

from shared.tables import build_static_autofilter_model_table_context
from ..models import Book


async def autofilter_table(request):
    context = await build_static_autofilter_model_table_context(request, model=Book, table_name="Books")
    return render(request, "library_app/autofilter_table.html", context)
