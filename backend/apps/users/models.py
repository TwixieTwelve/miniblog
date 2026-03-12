from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    avatar = models.ImageField(
        upload_to="avatars/",
        default="default_avatar.png"
    )

    status = models.CharField(
        max_length=200,
        blank=True
    )

    def __str__(self):
        return self.user.username

    @property
    def avatar_url(self):

        if self.avatar:
            return self.avatar.url

        return "/media/default_avatar.png"