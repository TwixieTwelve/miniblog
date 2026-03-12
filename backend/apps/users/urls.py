from django.urls import path
from .views import (
    UsersListView,
    FriendsListView,
    UserProfileView,
    follow_user,
    unfollow_user
)

from .views import create_post

from .views import profile_view, edit_profile

from .views import register_view, login_view
from django.contrib.auth.views import LogoutView



from .views import logout_view

urlpatterns = [
    path("", UsersListView.as_view(), name="users-list"),
    path("friends/", FriendsListView.as_view(), name="friends-list"),

    path("<int:user_id>/", UserProfileView.as_view(), name="user-profile"),

    path("follow/<int:user_id>/", follow_user, name="follow-user"),
    path("unfollow/<int:user_id>/", unfollow_user, name="unfollow-user"),

    path("create-post/", create_post, name="create-post"),

    path("profile/", profile_view, name="profile"),

    path("edit-profile/", edit_profile, name="edit-profile"),

    path("register/", register_view, name="register"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
]

