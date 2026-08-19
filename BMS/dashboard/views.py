from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookForm, CategoryForm
from .models import Book, Category
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def dashboard(request):

    return render(request,"dashboard.html")
# =========================
# BOOK VIEWS
# =========================

def book_list(request):
    books = Book.objects.select_related("category").all()

    return render(request,"book_list.html", {"books": books})


def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, "Book created successfully.")
            return redirect("book_list")
    else:
        form = BookForm()

    return render(
        request,
        "book_create.html",
        {
            "form": form,
            "title": "Add Book",
            "button_text": "Create Book",
        }
    )


def book_detail(request, pk):
    book = get_object_or_404(
        Book.objects.select_related("category"),
        pk=pk
    )

    return render(
        request,
        "book_detail.html",
        {"book": book}
    )


def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == "POST":
        form = BookForm(
            request.POST,
            request.FILES,
            instance=book
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Book updated successfully.")
            return redirect("book_list")
    else:
        form = BookForm(instance=book)

    return render(
        request,
        "book_create.html",
        {
            "form": form,
            "book": book,
            "title": "Edit Book",
            "button_text": "Update Book",
        }
    )


def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == "POST":
        book.delete()
        messages.success(request, "Book deleted successfully.")
        return redirect("book_list")

    return render(
        request,
        "book_confirm_delete.html",
        {"book": book}
    )


# =========================
# CATEGORY VIEWS
# =========================

def category_list(request):
    categories = Category.objects.all()

    return render(
        request,
        "category_list.html",
        {"categories": categories}
    )


def category_create(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Category created successfully.")
            return redirect("category_list")
    else:
        form = CategoryForm()

    return render(
        request,
        "category_create.html",
        {
            "form": form,
            "title": "Add Category",
            "button_text": "Create Category",
        }
    )


def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == "POST":
        form = CategoryForm(
            request.POST,
            instance=category
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Category updated successfully.")
            return redirect("category_list")
    else:
        form = CategoryForm(instance=category)

    return render(
        request,
        "category_create.html",
        {
            "form": form,
            "category": category,
            "title": "Edit Category",
            "button_text": "Update Category",
        }
    )


def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == "POST":
        category.delete()
        messages.success(request, "Category deleted successfully.")
        return redirect("category_list")

    return render(
        request,
        "category_confirm_delete.html",
        {"category": category}
    )