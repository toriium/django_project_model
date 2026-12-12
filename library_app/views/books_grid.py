from django.shortcuts import render

from ..models import Book


async def books_grid(request):
    # Materialized here (async for): the template is rendered synchronously and can't run queries in an async view
    books = [book async for book in Book.objects.select_related("author").order_by("title")]
    return render(request, "library_app/books_grid.html", {"books": books})
