from django import forms
from .models import Book, Category


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name", "description"]

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Category name",
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Category description",
            }),
        }


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            "title",
            "author",
            "isbn",
            "category",
            "description",
            "publisher",
            "publication_date",
            "pages",
            "language",
            "cover",
            "status",
            "quantity",
            "available_quantity",
        ]

        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Book title",
            }),
            "author": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Author name",
            }),
            "isbn": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "ISBN",
            }),
            "category": forms.Select(attrs={
                "class": "form-control",
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 5,
            }),
            "publisher": forms.TextInput(attrs={
                "class": "form-control",
            }),
            "publication_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date",
            }),
            "pages": forms.NumberInput(attrs={
                "class": "form-control",
            }),
            "language": forms.TextInput(attrs={
                "class": "form-control",
            }),
            "cover": forms.ClearableFileInput(attrs={
                "class": "form-control",
            }),
            "status": forms.Select(attrs={
                "class": "form-control",
            }),
            "quantity": forms.NumberInput(attrs={
                "class": "form-control",
                "min": 0,
            }),
            "available_quantity": forms.NumberInput(attrs={
                "class": "form-control",
                "min": 0,
            }),
        }

    def clean(self):
        cleaned_data = super().clean()

        quantity = cleaned_data.get("quantity")
        available_quantity = cleaned_data.get("available_quantity")

        if (
            quantity is not None
            and available_quantity is not None
            and available_quantity > quantity
        ):
            self.add_error(
                "available_quantity",
                "Available quantity cannot be greater than total quantity."
            )

        return cleaned_data