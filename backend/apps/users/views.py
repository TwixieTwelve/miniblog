from django.contrib.auth import get_user_model
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect, get_object_or_404
from apps.posts.models import Post

from apps.friends.models import Friendship

from apps.posts.forms import PostForm

from django.contrib.auth.decorators import login_required
from .models import Profile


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


'''class UserProfileView(LoginRequiredMixin, TemplateView):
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
        })'''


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


'''class UserProfileView(LoginRequiredMixin, TemplateView):
    template_name = "users/profile.html"

    def get(self, request, user_id, *args, **kwargs):

        profile_user = get_object_or_404(User, id=user_id)

        posts = Post.objects.filter(
            author=profile_user
        ).order_by("-created_at")

        form = PostForm()

        return render(request, self.template_name, {
            "profile_user": profile_user,
            "posts": posts,
            "form": form
        })'''


class UserProfileView(LoginRequiredMixin, TemplateView):
    template_name = "users/profile.html"

    def get(self, request, user_id, *args, **kwargs):

        profile_user = get_object_or_404(User, id=user_id)

        # проверяем подписку
        is_friend = Friendship.objects.filter(
            user=request.user,
            friend=profile_user
        ).exists()

        posts = Post.objects.filter(
            author=profile_user
        ).order_by("-created_at")

        form = PostForm()

        return render(request, self.template_name, {
            "profile_user": profile_user,
            "is_friend": is_friend,
            "posts": posts,
            "form": form
        })

def create_post(request):

    if request.method == "POST":

        form = PostForm(request.POST)

        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()

    return redirect("user-profile", user_id=request.user.id)





@login_required
def profile_view(request):

    profile = request.user.profile

    return render(request, "users/profile.html", {"profile": profile})




@login_required
def edit_profile(request):

    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":

        status = request.POST.get("status")
        avatar = request.FILES.get("avatar")

        profile.status = status

        if avatar:
            profile.avatar = avatar

        profile.save()

        return redirect("profile")

    return render(request, "users/edit_profile.html", {"profile": profile})