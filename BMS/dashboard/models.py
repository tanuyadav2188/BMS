from django.db import models


class Category(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    description = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["name"]
        verbose_name = "Category"
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Book(models.Model):


    STATUS_CHOICES = [
        ("available", "Available"),
        ("borrowed", "Borrowed"),
        ("reserved", "Reserved"),
        ("maintenance", "Maintenance"),
    ]

    title = models.CharField(
        max_length=255
    )

    author = models.CharField(
        max_length=200
    )

    isbn = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        null=True
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="books"
    )

    description = models.TextField(
        blank=True
    )

    publisher = models.CharField(
        max_length=200,
        blank=True
    )

    publication_date = models.DateField(
        blank=True,
        null=True
    )

    pages = models.PositiveIntegerField(
        blank=True,
        null=True
    )

    language = models.CharField(
        max_length=50,
        default="English"
    )

    cover = models.ImageField(
        upload_to="books/covers/",
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="available"
    )

    quantity = models.PositiveIntegerField(
        default=1
    )

    available_quantity = models.PositiveIntegerField(
        default=1
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

