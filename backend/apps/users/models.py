from django.conf import settings
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model


'''class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    avatar = models.ImageField(
        upload_to="avatars/",
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=140,
        blank=True
    )

    def __str__(self):
        return self.user.username'''
    

from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    avatar = models.ImageField(upload_to="avatars/", null=True, blank=True)

    status = models.CharField(max_length=200, blank=True)

    avatar = models.ImageField(
        upload_to="avatars/",
        default="default_avatar.png"
    )

    def __str__(self):
        return self.user.username



User = get_user_model()


@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)



@property
def avatar_url(self):

    if self.avatar:
        return self.avatar.url

    return "/media/default_avatar.png"
        