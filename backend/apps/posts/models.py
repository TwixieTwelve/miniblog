from django.db import models
from django.conf import settings
from apps.friends.models import Friendship


# =========================
# Custom Manager
# =========================

class PostManager(models.Manager):

    def feed_for_user(self, user):

        friends_ids = Friendship.objects.filter(
            user=user
        ).values_list("friend_id", flat=True)

        return self.filter(
            author__in=list(friends_ids) + [user.id]
        ).select_related(
            "author",
            "category"
        ).order_by("-created_at")


# =========================
# Category Model
# =========================

class Category(models.Model):

    name = models.CharField(max_length=100)

    slug = models.SlugField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.name


# =========================
# Post Model
# =========================

class Post(models.Model):

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="posts",
        null=True,
        blank=True
    )

    title = models.CharField(max_length=200)
    
    content = models.TextField(max_length=280)

    views_count = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    # подключаем кастомный manager
    objects = PostManager()

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["created_at"]),
        ]

    def __str__(self):
        return f"{self.author} - {self.content[:30]}"