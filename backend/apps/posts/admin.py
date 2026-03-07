from django.contrib import admin

from .models import Post, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = ("name", "slug")

    prepopulated_fields = {"slug": ("name",)}


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "author",
        "category",
        "created_at",
        "views_count",
    )

    list_filter = (
        "category",
        "created_at",
    )

    search_fields = (
        "content",
        "author__username",
    )
