from django.contrib.auth import get_user_model
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect, get_object_or_404
from apps.posts.models import Post

from apps.friends.models import Friendship

from apps.posts.forms import PostForm

from django.contrib.auth.decorators import login_required
from .models import Profile

from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm

from apps.posts.forms import PostForm  # убедись, что импорт есть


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

        form = PostForm()

        return render(request, self.template_name, {
            "profile_user": profile_user,
            "posts": posts,
            "form": form,
            "is_friend": is_friend
        })





from apps.posts.forms import PostForm

def create_post(request):

    if request.method == "POST":

        form = PostForm(request.POST)

        if form.is_valid():

            post = form.save(commit=False)
            post.author = request.user
            post.save()  # ✅ теперь у поста есть ID

            # 🔥 теперь безопасно добавляем теги
            tags = request.POST.get("tags")

            if tags:
                tag_list = [tag.strip() for tag in tags.split(",")]
                post.tags.set(tag_list)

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


#REGISTER

def register_view(request):

    if request.user.is_authenticated:
        return redirect(f"/users/{request.user.id}/")

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect(f"/users/{user.id}/")

    else:
        form = RegisterForm()

    return render(request, "users/register.html", {"form": form})



#LOGIN

def login_view(request):

    if request.user.is_authenticated:
        return redirect(f"/users/{request.user.id}/")

    if request.method == "POST":

        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():

            user = form.get_user()
            login(request, user)

            return redirect(f"/users/{user.id}/")

    else:
        form = AuthenticationForm()

    return render(request, "users/login.html", {"form": form})


#LOGOUT


from django.contrib.auth import logout

def logout_view(request):

    logout(request)

    return redirect("/users/login/")