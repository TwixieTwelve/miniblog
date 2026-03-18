from django.db import models
from django.conf import settings
from apps.friends.models import Friendship

from django.contrib.auth import get_user_model

from taggit.managers import TaggableManager

from django.urls import reverse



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

    tags = TaggableManager()

    # подключаем кастомный manager
    objects = PostManager()

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["created_at"]),
        ]

    def __str__(self):
        return f"{self.author} - {self.content[:30]}"
    

    def get_absolute_url(self):
        return reverse('post-detail-page', args=[self.id])

    from django.contrib.auth import get_user_model

User = get_user_model()





class PostLike(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="likes"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = ("user", "post")

    def __str__(self):
        return f"{self.user} likes {self.post.id}"