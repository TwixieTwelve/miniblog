'''from django.urls import path
from .views import FeedView

app_name = "posts"

urlpatterns = [
    path("feed/", FeedView.as_view(), name="feed"),
]'''




'''urlpatterns = [
    path('feed/', FeedPageView.as_view(), name='feed-page'),   # HTML
    path('', FeedView.as_view(), name='feed-api'),             # API
]'''



from django.urls import path
from .views import FeedView, FeedPageView, PostDetailAPIView, PostDetailPageView

urlpatterns = [
    path("feed/", FeedPageView.as_view(), name="feed-page"),
    path("", FeedView.as_view(), name="feed-api"),

    path("api/<int:post_id>/", PostDetailAPIView.as_view(), name="post-detail-api"),
    path("<int:post_id>/", PostDetailPageView.as_view(), name="post-detail-page"),
]