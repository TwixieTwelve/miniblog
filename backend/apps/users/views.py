'''from django.contrib.auth import get_user_model
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.shortcuts import redirect
from apps.friends.models import Friendship



User = get_user_model()


class UsersListView(LoginRequiredMixin, TemplateView):
    template_name = "users/users_list.html"

    def get(self, request, *args, **kwargs):
        users = User.objects.exclude(id=request.user.id)
        return render(request, self.template_name, {"users": users})
    





def add_friend(request, user_id):
    friend = User.objects.get(id=user_id)

    Friendship.objects.get_or_create(
        user=request.user,
        friend=friend
    )

    return redirect("users-list")'''




from django.contrib.auth import get_user_model
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect, get_object_or_404
from apps.posts.models import Post

from apps.friends.models import Friendship

User = get_user_model()


class UsersListView(LoginRequiredMixin, TemplateView):
    template_name = "users/users_list.html"

    def get(self, request, *args, **kwargs):
        users = User.objects.exclude(id=request.user.id)

        return render(request, self.template_name, {
            "users": users
        })


class FriendsListView(LoginRequiredMixin, TemplateView):
    template_name = "users/friends_list.html"

    def get(self, request, *args, **kwargs):
        friendships = Friendship.objects.filter(user=request.user)

        friends = User.objects.filter(
            id__in=friendships.values_list("friend_id", flat=True)
        )

        return render(request, self.template_name, {"friends": friends})


class UserProfileView(LoginRequiredMixin, TemplateView):
    template_name = "users/profile.html"

    def get(self, request, user_id, *args, **kwargs):
        profile_user = get_object_or_404(User, id=user_id)

        is_friend = Friendship.objects.filter(
            user=request.user,
            friend=profile_user
        ).exists()

        posts = Post.objects.filter(
            author=profile_user
        ).order_by("-created_at")

        return render(request, self.template_name, {
            "profile_user": profile_user,
            "is_friend": is_friend,
            "posts": posts
        })


def follow_user(request, user_id):
    friend = get_object_or_404(User, id=user_id)

    Friendship.objects.get_or_create(
        user=request.user,
        friend=friend
    )

    return redirect("user-profile", user_id=user_id)


def unfollow_user(request, user_id):
    friend = get_object_or_404(User, id=user_id)

    Friendship.objects.filter(
        user=request.user,
        friend=friend
    ).delete()

    return redirect("user-profile", user_id=user_id)