from django.urls import path
from .views import FeedView, FeedPageView, PostDetailAPIView, PostDetailPageView

from .views import toggle_like

urlpatterns = [
    path("feed/", FeedPageView.as_view(), name="feed-page"),
    path("", FeedView.as_view(), name="feed-api"),

    path("api/<int:post_id>/", PostDetailAPIView.as_view(), name="post-detail-api"),
    path("<int:post_id>/", PostDetailPageView.as_view(), name="post-detail-page"),
    path("like/<int:post_id>/", toggle_like, name="post-like"),
]