'''from django.urls import path
from .views import UsersListView, add_friend

urlpatterns = [
    path("", UsersListView.as_view(), name="users-list"),
    path("add/<int:user_id>/", add_friend, name="add-friend"),
]'''


from django.urls import path
from .views import (
    UsersListView,
    FriendsListView,
    UserProfileView,
    follow_user,
    unfollow_user
)

urlpatterns = [
    path("", UsersListView.as_view(), name="users-list"),
    path("friends/", FriendsListView.as_view(), name="friends-list"),

    path("<int:user_id>/", UserProfileView.as_view(), name="user-profile"),

    path("follow/<int:user_id>/", follow_user, name="follow-user"),
    path("unfollow/<int:user_id>/", unfollow_user, name="unfollow-user"),
]