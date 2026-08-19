from django.contrib import admin
from .models import Book, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "created_at",
    )

    search_fields = (
        "name",
    )


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "author",
        "category",
        "isbn",
        "status",
        "quantity",
        "available_quantity",
        "created_at",
    )

    list_filter = (
        "status",
        "category",
        "language",
    )

    search_fields = (
        "title",
        "author",
        "isbn",
    )

    ordering = (
        "-created_at",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )